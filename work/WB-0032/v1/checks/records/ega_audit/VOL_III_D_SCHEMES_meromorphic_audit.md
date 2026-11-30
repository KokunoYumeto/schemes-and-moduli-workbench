# Completion and meromorphic sections: targeted audit and credit

Date: 29 November 2026. Checker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; the runtime does not expose a separate effort setting. These are targeted proof checks after reading the earlier proofs, not independent re-proofs. No human check is claimed. This document contains original audit prose and proposed proofs; it is not a finished paper.

## Decisions that affect the volume

The completion formula attached to EGA III 4.3.6 was corrected by EGA itself: the errata in III, second part, printed p. 218, replace equality by inclusion. The original assertion that analytic integrality implies unibranchness remains valid. The explicit formal-exponential counterexample explains the correction but does not establish priority for discovering it.

The meromorphic-section corrections on cote 23, scans 045–047, belong to **Lê Dũng Tráng**. His covering letter, scan 044, is dated 11 January 1968. The transcribed sheet, rather than the identity of the archive's principal author, determines this credit. The corrected local definition, the warning about stalks, and the fixes to Cartier-divisor formulas must not be presented as discoveries of this volume.

Both counterexample constructions in the research return have a published predecessor of precisely the relevant form. Steven L. Kleiman's *Misconceptions about K_X* (1979), pp. 203–204, gives the square-zero thickening of a projective line and the dense family of square-zero skyscraper summands. The first research example is an exact specialization. The second is the same construction over an algebraically closed field; its infinite-field version uses a dense subfamily of rational closed points. Both require explicit credit to Kleiman. I read all four pages of the article from the primary ETH scans. The unsuccessful PDF endpoint was replaced by its publicly linked IIIF manifest and page images; access was not inferred from metadata.

The surviving cycle entry is an editorial correction. State its elementary mathematical convention term by term: every prime cycle with nonzero coefficient has codimension p. The wording “support is purely of codimension p,” when support means the union of closed subsets, is insufficient because nested prime terms disappear from that union. No additional historical error is asserted here; this is a precision required in the volume's own statement.

## Classification and exact places

| Existing id | Classification | What has been checked | Credit and source relation |
|---|---|---|---|
| E:RESEARCH_SA23:SA23-D-11 | True theorem and counterexample, attached to an already published correction | Localization identity, equality criterion, formal-exponential example, and the full repaired unibranch argument | EGA III 4.3.6, p. 133; EGA III-2 errata, p. 218. The correction is known. |
| E:RESEARCH_SA23:SA23-D-12 | Published counterexample specialized; known definition repaired | Finite-type square-zero example, restriction failure, and sheaf equivalence | Lê, c23/044–045; Kleiman (1979), p. 203, with base A=k[t] and maximal ideal (t). |
| E:RESEARCH_SA23:SA23-D-13 | Published counterexample construction specialized | Every stalk localization and every neighborhood obstruction in the infinite-field form | Lê, c23/045; Kleiman (1979), p. 204. Over algebraically closed k, his B=k[x,y], p=(x) gives exactly this construction. |
| E:RESEARCH_SA23:SA23-D-14 | Known restoration of definitions and elementary consequences | Injection, regular-section units, admissible pullback denominators, positive cone, and divisor inequality | Lê, c23/045–046; Kleiman (1979), p. 204 for the definition and flat pullback; Stacks, Tags 01WZ and 01X2 for overlapping definitions. |
| E:RESEARCH_SA23:SA23-D-15 | Editorial coefficient correction with valid mathematical conclusion | Multiplication trivialization and the canonical-section coefficient | Lê, c23/046; original EGA IV 21.2.9, p. 261. The conclusion div(s_D)=D is already correct. |
| E:RESEARCH_SA23:SA23-D-16 | Editorial notation correction | Finite support on a quasi-compact space and termwise codimension decomposition | Lê, c23/047; EGA IV 21.6.1–2, pp. 270–271. The supplied EGA transcription already uses the corrected typeface. |

The original return has the six statements and proofs in `source/returns/RESEARCH_SA23/RESEARCH_SA23/sections/algebra_D.tex`, lines 463–518, 550–608, 610–657, 659–731, 733–775, and 777–804, respectively. The proposition labels are stable ledger ids; do not mint replacements merely to record this check.

The canceled proposals concerning IV 21.2.12 and 21.3.6 on c23/047 are withdrawn writing, not two further counterexamples. Their preservation as canceled manuscript entries is appropriate; publishing them as asserted results is not.

## 1. Completion and the generic formal fiber

Let (A,m) be a Noetherian local domain, let B be its m-adic completion, and assume B is a domain. Set K=Frac(A) and L=Frac(B). Faithful flatness makes A a subring of B. For S=A minus {0}, localization commutes with extension of scalars and yields

\[
K\otimes_A B=S^{-1}B\subseteq L.
\]

The inclusion is an equality if and only if S^{-1}B is a field. Since B is a domain, this holds if and only if the only prime ideal of B disjoint from S is the zero ideal. Equivalently, the generic formal fiber has just its zero prime. This is a criterion about all primes over zero, not merely about minimal primes.

### An explicit strict inclusion

Take A=Q[x,y]_(x,y) and B=Q[[x,y]]. The completion description follows directly by identifying A/(x,y)^n with Q[x,y]/(x,y)^n and taking the inverse limit. Write h(x)=exp(x)-1, interpreted as a formal power series, and g=y-h(x). Substitution y=h(x) is a surjective homomorphism B→Q[[x]] whose kernel is (g). Indeed, the formal coordinate change y↦y+h(x) is an automorphism, and substitution y=0 has kernel (y). Consequently (g) is a nonzero prime of B.

For clarity, transcendence of exp(x) needs no analytic theorem. If it were algebraic over Q(x), let P(T)=T^d+sum_(j<d) a_j(x)T^j be its monic minimal polynomial. Its constant coefficient a_0 is nonzero, because exp(x) is nonzero and P is irreducible. Differentiating P(exp(x))=0 and subtracting dP(exp(x))=0 gives a polynomial of degree less than d vanishing at exp(x). Minimality forces every coefficient to vanish, in particular a_0'=d a_0. Write a_0=u/v with nonzero polynomials u,v. Then u'v-uv'=duv. The left side has degree strictly smaller than deg(u)+deg(v), whereas the right side has exactly that degree in characteristic zero. This contradiction proves transcendence. Replacing exp(x) by h(x)+1 preserves algebraicity, so h is also transcendental.

A polynomial in x,y that vanishes at y=h(x) must therefore be zero. Each denominator outside (x,y) has nonzero constant term and substitutes to a unit in Q[[x]]. Thus (g)∩A=0. The prime (g) survives in S^{-1}B, showing that it is not a field. Equivalently, 1/g cannot be b/a with b∈B and nonzero a∈A: such an equality would put a=bg in (g)∩A. This checks the claimed strict inclusion and gives an explicit missing fraction.

### Why the unibranch conclusion survives

For every finite A-subalgebra C of K, flatness embeds C⊗_A B into K⊗_A B, hence into the field L. Therefore C⊗_A B is a domain. Because C is finite over the local ring A, it has finitely many maximal ideals n_1,…,n_r, all over m. Finite-module completion identifies C⊗_A B with the m-adic completion of C. The completion of a finite algebra over a local Noetherian ring is the product of the completions of C_(n_i). Each factor is nonzero, since its quotient by its maximal ideal is the nonzero residue field. A nonzero product of at least two rings has zero divisors, so r=1.

The normalization of A in K is the filtered union of its finite A-subalgebras. If C⊂D are two such algebras, D is integral over C, and contraction of its unique maximal ideal is the unique maximal ideal of C. Their union is consequently local: an element outside the union of the maximal ideals is already a unit in one finite subalgebra. This is the definition of unibranchness for a local domain. The erroneous equality was never needed.

Dependencies opened in the pinned Stacks source are the finite-module completion identity (Tag 00MA), faithful flatness (Tag 00MC), and finite-algebra completion decomposition (Tag 07N9). The completed proof is a reading of EGA's argument after its printed correction, not a new unibranch theorem. A final paper should cite the known theorem and use the short counterexample and precise generic-fiber criterion only where they add explanatory value.

## 2. Local regularity is the denominator condition

For a sheaf of commutative rings O on a space X, define S(U) to be the sections a∈O(U) for which multiplication by a is injective on every stalk over U. This is equivalent to multiplication by a being injective on O(V) for every open V⊂U. One implication follows by checking zero sections at their germs. Conversely, if a_x b_x=0, represent b_x near x and shrink until the product is the zero section; injectivity on that smaller open gives b_x=0. The condition is preserved under restriction, multiplication, and gluing, so S is a multiplicative subsheaf.

Checking only injectivity on O(U) omits an essential quantifier. Kleiman's example makes the omission visible even on a scheme of finite type. Let Y=P^1_k×A^1_k, let t denote the second coordinate, and let i:P^1_k→Y be its zero fiber. Set N=i_*O_P1(-1) and let X be the relative spectrum of the square-zero algebra O_Y⊕N. The multiplication is (a,m)(b,n)=(ab,an+bm). The algebra is coherent as an O_Y-module, so X is finite over Y and is Noetherian and of finite type. Its square-zero ideal gives a homeomorphism of underlying spaces.

Global sections are k[t]⊕H^0(P^1,O(-1))=k[t]. The vanishing is elementary on the two standard charts: a polynomial a(z) agreeing with z^{-1}b(z^{-1}) must be zero. Thus t is a nonzerodivisor on all global sections. On a standard affine chart, however, the algebra is k[z,t]⊕k[z], with t acting as zero on the second summand. Hence t annihilates (0,1), which is nonzero. Restriction does not take global nonzerodivisors to nonzerodivisors.

**Exact comparison with the publication.** Kleiman starts with any domain A with nonzero maximal ideal M, takes P^1_A, and thickens its M-fiber by O(-1). His choice A=k[t], M=(t) gives the example above, including the finite-type conclusion. This is `special_case_of`, not merely a similar method. No new counterexample or newly discovered EGA error should be claimed.

## 3. Regular germs need not extend as regular sections

Let k be infinite, R=k[x,y], N=direct-sum_(a∈k) R/(x,y-a), and A=R⊕N with square-zero multiplication. The ideal p=(x)⊕N is prime. Localizing at p kills every summand of N because y-a lies outside p. Each element of a direct sum has finite support, so a finite product of these elements kills any given element. Therefore A_p=R_(x), a local domain in which x is a nonzero nonunit.

Nevertheless the stalk S_p of locally regular sections consists only of units. A unit in A_p extends to a unit on some neighborhood, so units lie in S_p. For the converse, represent a germ on a principal neighborhood D(s) of p by b/s^n. If its image in R_(x) is a nonunit, its R-component b_R is divisible by x. Since s is outside p, the polynomial s_R(0,y) is nonzero. Infinitude of k provides a∈k at which it is nonzero. The a-summand of N remains nonzero after localization at s, while b/s^n annihilates it because b_R(0,a)=0. Thus the representative is a zero divisor on that neighborhood. A section regular at every stalk would induce an injective multiplication map on sections there, a contradiction. This holds for any representative on a smaller principal neighborhood as well.

Consequently, if M is the sheaf obtained by localizing O at S, then M_p=R_(x), whereas the total quotient ring of O_p is k(x,y). In particular 1/x is absent from the meromorphic stalk.

**Exact comparison with Kleiman.** On p. 204 he takes a domain B with a nonzero nonmaximal prime p equal to the intersection of the maximal ideals containing it. His square-zero ideal is the direct sum of the residue fields at those maximal ideals. For algebraically closed k, B=k[x,y] and p=(x) give exactly the example above. Over an arbitrary infinite field, the rational maximal ideals (x,y-a) form a subfamily with the same density needed by the argument: their intersection is (x). The extra field scope is an elementary variation of his construction, not a claim of a new obstruction.

Stacks Tag 01X3 is related but not the same statement. Its square-zero algebra over C[x] has a skyscraper summand at every closed point, and it proves O_X=K_X. It does not assert the strict inclusion at the particular height-one local domain used here. An exact `same` link to that tag would lose an essential conclusion. The Noetherian repair is separately stated and proved in the Stacks lemma `lemma-locally-Noetherian-K`: every regular element of a local ring extends regularly after shrinking because its annihilator is finitely generated. Hence this example does not refute the Noetherian stalk theorem.

## 4. Meromorphic units, pullback, and Cartier positivity

Let M=O[S^{-1}], with localization interpreted as a sheaf. Since the allowed denominators are regular at each stalk, the map O→M is injective. A locally regular section u of M is locally a fraction a/t with a∈O and t∈S. If a_x b_x=0 in O_x, then u_x b_x=0 in M_x; regularity of u_x and injectivity of O_x→M_x imply b_x=0. Thus a is locally regular, so t/a is an inverse to u. Uniqueness of inverses glues these local sections. Conversely a unit is regular at every stalk. This proves S(M)=M^×.

The same argument applied to a section of O that becomes a unit in M proves O∩M^×=S. This intersection is an equality of subsheaves, not the assertion that every nonzerodivisor of every isolated M-stalk is a unit. The preceding counterexample shows why that distinction matters.

For a morphism of ringed spaces f:X'→X, let S_f(U) consist of those elements of S(U) whose pullbacks to f^{-1}(U) are locally regular. Restriction and gluing show that S_f is a multiplicative subsheaf. Its pullback maps to units in M_X', so the universal property gives the unique map

\[
f^{-1}(O_X[S_f^{-1}])\longrightarrow M_{X'}
\]

extending the structure map. One must restrict the source denominators before localizing; arbitrary morphisms do not preserve all regular sections. Flat maps of schemes do preserve them by tensoring an injective multiplication map, as in the Stacks pullback lemma.

The positive Cartier-divisor subsheaf is the image of S in M^×/O^×. Its intersection with its negative is zero because a regular section with regular reciprocal is an O-unit. If D|_U is represented by g∈M^×(U), then div(f)|_U≥D|_U precisely when f/g belongs locally to S; membership glues, so this is equivalent to f=tg for t∈S(U). This checks both the order and the global-on-U form of the inequality. Every assertion is at the sheaf level, which is exactly the correction specified by Lê.

## 5. The coefficient in an invertible fractional ideal

Let J⊂M be invertible. The map J⊗_O M→M induced by inclusion is multiplication: j⊗a↦ja. On a trivializing open where J=Of, a section with coefficient a in the basis f maps to fa. It does not map to f^{-1}a. For J=zO on Spec Q[z], the coefficient 1 maps to z, giving an immediate test of the printed reciprocal expression.

For D=div(g), use O(D)=Og^{-1}. Under multiplication, the preimage of the meromorphic function 1 has coefficient g in the basis g^{-1}. The divisor of this coefficient is D. Thus the canonical meromorphic section s_D satisfies div(s_D)=D. The function 1 in the ambient meromorphic ring and the coefficient g in the line-bundle basis play different roles. The final equality in EGA is valid; Lê repairs the identification used to explain it.

## 6. Cycles and the notation correction

Define a cycle as a locally finite family of integer coefficients on irreducible closed subsets. Define its codimension-p part by restricting that family to the irreducible closed subsets of codimension p. On a Noetherian scheme every locally finite family of nonempty subsets is finite: cover the space by finitely many neighborhoods, each meeting only finitely many members. Each occurring prime has finite codimension because its local ring is Noetherian. Grouping the finitely many terms by codimension therefore gives a unique finite sum of homogeneous cycles. This proves the direct-sum decomposition with the explicitly termwise convention.

For precision, defining homogeneous cycles merely by the pure codimension of the *union* of their supports does not work. On an integral positive-dimensional Noetherian scheme, [X]+[Z] and [X] have union of support X, while their difference [Z] has positive codimension. The termwise convention is the one required for the alleged subgroup and the direct sum. This clarification should be made in our own formulation, independently of any historical typography.

The supplied EGA LaTeX at `ega4-21b-fr.tex:35` already has the corrected Fraktur symbol. The manuscript transcription at c23/047 is evidence that Lê requested the correction. No image of the original printed p. 271 was compared in this audit, so do not record an original-print visual check.

## Source notes and remaining gates

Primary sources opened and used are listed with hashes in the companion source manifest. The historical source-reading checks are transcription checks for the supplied archive and EGA LaTeX, and scan readings for Kleiman. No original manuscript ink was available in this audit.

There is no unresolved proof gap in the six corrected formulations above. Publication still requires the volume's separate worker to attack its selected main statement from the statement alone; this audit cannot be relabeled as that event. Final paper labels, exact consolidation links, Stacks units, full reference integration, and typesetting remain the main writer's tasks. No assertion that the entire dossier or the other 421 correction-ledger entries have been mathematically checked follows from this record.

### Verified references

Grothendieck, A., & Dieudonné, J. (1961). Éléments de géométrie algébrique III: Étude cohomologique des faisceaux cohérents, première partie. *Publications Mathématiques de l'IHÉS, 11*, 5–167. Relevant place: III 4.3.6, pp. 132–133; supplied machine-readable transcription opened.

Grothendieck, A., & Dieudonné, J. (1963). Éléments de géométrie algébrique III: Étude cohomologique des faisceaux cohérents, seconde partie. *Publications Mathématiques de l'IHÉS, 17*, 5–91. Relevant place: errata to III 4.3.6, cumulative chapter p. 218; supplied machine-readable transcription opened. The chapter pagination differs from the journal issue pagination.

Grothendieck, A., & Dieudonné, J. (1967). Éléments de géométrie algébrique IV: Étude locale des schémas et des morphismes de schémas, quatrième partie. *Publications Mathématiques de l'IHÉS, 32*, 5–361. Relevant places: 20.1.3–11, 21.1.5–6, 21.2.9, and 21.6.1–2; supplied machine-readable transcription opened. The final cycle typeface in that transcription is normalized.

Kleiman, S. L. (1979). Misconceptions about K_X. *L'Enseignement Mathématique, 25*, 203–206. https://doi.org/10.5169/seals-50379 . All four primary scan pages read on 29 November 2026; mathematical comparisons use pp. 203–204. The issue number is omitted because the publisher metadata and the Stacks bibliography differ on that field.

Lê Dũng Tráng. (1968, January 11). Letter and errata sent to A. Grothendieck [Manuscript transcription]. Montpellier archive, cote 23, scans 044–047, in the supplied transcription of record.

The Stacks Project Authors. (Pinned source a04446e). *The Stacks Project*. Algebra, Tags 00MA, 00MC, 07N9; Divisors, Tags 01WZ, 01X2, 01X3 and the surrounding meromorphic-section lemmas. Individual statements were read in the attached source; no general `same` claim is inferred from section titles.
