# Nonauthor referee: the explicit normal local Goldman domain and its double

**Reviewer:** GPT-6 Astra (OpenAI), ChatGPT Pro mode, separate source-aware worker `additional_comparison_finish`. **Date:** 3 December 2026 UTC. This is AI mathematical verification, not human or formal proof-assistant verification. The reviewer authored neither frozen construction below.

## 1. Verdict and exact evidence boundary

**PASS:** the explicit intersection is a normal local domain of dimension two with exactly the four asserted primes, the two asserted coordinate quotients and DVR localizations, fraction field obtained by inverting xy, and the specified failure of complete integral closure. Both complete frozen derivations and every line of the current manuscript proof were checked. The stronger coordinate localization identities and both adverse controls are valid. The adjacent dimension-two sufficient-input corollary also passes, including all features of the resulting counterexample in Theorem B.

The current Henselian source is `papers/henselian/VOL_III_D_SCHEMES_papers_henselian.tex`, SHA-256 `0753995db6111298332864e498cf6dbae37050a2f7f9053572f8816ea9e1e913`. Exact statements, complete proof blocks and the separate control/application paragraphs are bound in `GOLDMAN_SOURCE_BINDING.json`, SHA-256 `69587362e781075da88a2740b1dbc708c8e0e447774feb7ea0f88e659d4a0eca`.

| Evidence | Fixation | Actual exposure and role |
|---|---|---|
| `goldman_continuation/NORMAL_LOCAL_GOLDMAN_CONSTRUCTION.md`, SHA `8d3c8b31e9dd4c7ee4ba2e980287d94680ef59391983f36dacea38c2fec7f824` | 2026-12-03T02:42:43.816187+00:00; manifest SHA `5ede6438b26d3c1610f5e9457f20e228c8e044f6c7f6ed4d3edbb7f244cd3755` | Original construction after the literal existence question, permitted failed-route context and primary-literature reading. Two accidental project-related search snippets were disclosed; neither page was opened. No target manuscript or comparison report was read. This is not a pure statement-only derivation. |
| `goldman_independent/independent_proof.md`, SHA `bd8f6319da60b4309542c74737b24bbfb04fb78f8522be2bf1df105483de7e47` | 2026-12-03T02:54:15Z; manifest SHA `2f2325bab381b8fe7bab3788a4b9879ad5230cda660ed1c229d1e70674e59cac` | Separate literal-statement-only reconstruction. No target proof, overview, other project file, parent proof summary, comparison report or external mathematical source before fixation. |

Paths in this table are relative to `research/stage2/`. The complete exposure logs were read and their hashes verified: `416bf34f36373aca1475750c1aadd0cd7692f960ce4009b8f1017c94aa309792` for the original construction, and `01968699efcd28504eb8a04113baa680ee1d8c7354d3a7a91d1f5d85f929731d` for the separate reconstruction. Their different boundaries remain distinct. Agreement of arguments is not used as a substitute for the recorded exposure evidence.

The source-aware reading covers the whole new construction, its controls, the dimension-two corollary, the strict-henselization passage in Theorem B, the complete Goldman-double proof, its nonseparated/non-Noetherian conclusion, and the finite-cover proof. It does not assert another whole-paper reading of all untouched Henselian material. The dimension-two corollary is a checked **derived consequence** of elementary dimension/prime-avoidance facts and previously established inputs. It was not separately supplied to the fresh worker and is not labelled a new statement-only reconstruction.

## 2. Claim-by-claim comparison

The reports call the intersection A; the manuscript calls it B because A is later reserved for a strict henselization. This is only a notation change.

| Assertion | Frozen evidence | Current-source check |
|---|---|---|
| Every primitive positive weight defines a DVR with residue k(T) | Both reports explicitly identify a unimodular Laurent change of variables | Exact argument present; works over every field |
| Constant-residue factors and their intersection are normal | Monic equation plus relative algebraic closure of k in k(T) | Exact argument present; no perfectness assumption |
| Locality, residue field k and maximal ideal of strict-positive weights | Original report proves the zero set of the weight function is open and closed; fresh report directly proves a common residue constant | Both arguments complete; target follows the first |
| Frac(B)=k(x,y), B[1/(xy)]=k(x,y) | Polynomial inclusion and a uniform denominator estimate | Exact, universal in all positive weights |
| Principal radicals Pₓ=√(xB), Pᵧ=√(yB) | Positive lower bound using finite piecewise-affine weight functions and both ends of the slope interval | Uniform exponent justified; no finite slope sample used |
| Coordinate quotients and localizations | Both reports prove the quotients; fresh report gives the shorter identities B[1/y]=Vₓ, B[1/x]=Vᵧ | Current proof incorporates the stronger identities and their denominator estimate |
| Complete four-point spectrum and dimensions | Every nonzero prime contains xy; quotient DVRs eliminate all further primes | Exact prime list, heights and incomparability proved |
| Normal but not completely integrally closed | h=x/(x+y) excluded at weight (1,1), with fixed multiplier xy for every hⁿ | Exact control valid in every characteristic |
| Removing scalar-residue constraints or one positive rational slope destroys locality | Original report has the first and a finite-sampling control; fresh report proves omission of any single rational slope | Current control has the strengthened assertion; exact inequalities clarified as recorded below |
| Dimension-two normal Goldman input yields the double counterexample | Derived from the checked construction and established Goldman-double/finite-cover results, plus the general dimension argument | Entire corollary and its application checked; derived-consequence evidence only |

## 3. Full mathematical audit of the construction

### 3.1 Valuations, normality and the fraction field

For a nonzero polynomial, the minimum weight is additive under multiplication because the minimum-weight initial polynomials multiply to a nonzero polynomial over a field. Thus subtraction on quotients defines vₐ,ᵦ on k(x,y). If au+bv=1, the Laurent monomials π=xᵘyᵛ and T=xᵇy⁻ᵃ give a unimodular change of exponent basis. They satisfy v(π)=1, v(T)=0 and k(x,y)=k(T)(π). Distinct powers of T in a Laurent coefficient cannot cancel to zero identically. Consequently the valuation is the π-adic DVR k(T)[π]_(π), with residue field k(T).

A nonconstant rational function z=P(T)/Q(T) makes T algebraic over k(z), since P(U)−zQ(U) is a nonzero polynomial. Hence z cannot be algebraic over k, because T is transcendental. This verifies relative algebraic closure for arbitrary k, including imperfect fields.

If z is integral over k+mₐ,ᵦ, a monic equation first forces vₐ,ᵦ(z)≥0; otherwise its highest power has uniquely least valuation. Its residue is then algebraic over k and hence lies in k. Each constant-residue factor is therefore integrally closed in k(x,y), and so is their intersection. Moreover k[x,y]_(x,y) lies in every factor: denominators with nonzero constant term have constant nonzero residue. This proves the fraction-field assertion independently of the Goldman localization calculation.

### 3.2 The locality step uses the residue condition at every rational transition

The source uses νᵣ(x)=1, νᵣ(y)=r for r>0. For fixed f=F/G, w_f(r)=νᵣ(F)−νᵣ(G) is continuous and piecewise affine with finitely many pieces and rational breakpoints. At r=b/a, vₐ,ᵦ(f)=a w_f(r). Nonnegativity on all rational slopes therefore implies nonnegativity everywhere.

The substantive step is openness of the zero set. At a rational zero, membership in k+mₐ,ᵦ gives a scalar c≠0 such that the **entire** minimum-weight polynomial of F equals that of cG. Their common finite support remains the source of minimum monomials in a neighborhood; all other terms remain heavier. Thus the two minimum weights stay equal in that neighborhood. At an irrational zero each polynomial has a unique least monomial; equality of their irrational weights forces identical exponent pairs. Those monomials stay minimal locally. This proves openness at every possible zero, not just at generic weights.

The zero set is also closed. Connectedness of (0,∞) shows that w_f is either identically zero or everywhere strictly positive. In the first case every valuation residue of f is a nonzero constant, so f⁻¹ belongs to every factor. The strict-positive elements form an ideal, by the valuation inequalities, and are precisely the nonunits. This proves locality. Subtract the residue at (1,1); the difference is either zero or strict-positive at that slope and hence everywhere, proving the residue field is exactly k.

The fresh proof establishes a slightly stronger intermediate statement directly: the residue constant is locally constant as a function of the positive real slope, so all constants coincide. This provides an independent complete justification of B=k+M. The original proof's zero-set version already implies the same conclusion by subtraction. The reciprocal parameters t=a/b and r=b/a used in the two reports are equivalent; their endpoint estimates were compared with the correct reversal.

### 3.3 Uniform denominator and radical estimates

For f=F/G with D=deg G, one has vₐ,ᵦ(F)≥0 and vₐ,ᵦ(G)≤D(a+b). Therefore (xy)^(D+1)f has strictly positive value at every positive weight and lies in B. This single exponent works simultaneously for the infinite defining family. It proves B[1/(xy)]=k(x,y), with xy a nonzero nonunit. Every nonzero prime must contain xy; otherwise it would extend to a nonzero proper prime of a field, which is impossible for a domain localization.

The endpoint limits of w_f give the usual coordinate valuations vₓ and vᵧ, so B⊂Vₓ∩Vᵧ. The centers Pₓ=B∩xVₓ and Pᵧ=B∩yVᵧ are prime. They are distinct and incomparable because x belongs only to the first and y only to the second. They lie strictly below the maximal ideal since x,y are both nonunits.

For 0≠f∈Pₓ, w_f is everywhere positive. Near zero it tends to the positive integer vₓ(f). On a sufficiently long tail it is affine with nonnegative slope vᵧ(f); a zero slope has positive constant value, while a positive slope eventually increases. On the intervening compact interval it has a positive minimum. Thus inf w_f>0, and one integer n gives νᵣ(fⁿ/x)>0 for every r. Hence fⁿ∈xB and Pₓ=√(xB). Symmetry gives the second radical. This uniform argument is valid without Noetherianity and is indispensable for controlling all primes.

### 3.4 Quotients, stronger coordinate localizations and the complete spectrum

For f of x-order zero, cancel the same x-power from its numerator and denominator. At sufficiently small r, the terms of least x-exponent determine νᵣ(f), giving r·ordᵧ(ρₓ(f)). Nonnegativity forces ρₓ(f)∈k[y]_(y). Conversely every rational function of y regular at zero belongs to B: subtract its value at zero to obtain strict-positive valuation at every weight. Thus B/Pₓ=k[y]_(y), with the symmetric formula for Pᵧ.

The source now includes the fresh reconstruction's shorter localization estimate. If f∈Vₓ is nonzero, write f=xʳP₀/Q₀ with r≥0 and P₀,Q₀∈k[x,y] indivisible by x. Set j=ordᵧQ₀(0,y). The denominator contains a monomial of weight bj; its minimum weight is at most bj, while the numerator polynomial has nonnegative weight. Therefore

\[
v_{a,b}(y^{j+1}f)\ge ra+b>0.
\]

This proves B[1/y]=Vₓ. The reverse inclusion uses only B⊂Vₓ and the invertibility of y there. Since y∉Pₓ, B_Pₓ=Vₓ follows; symmetry gives B[1/x]=B_Pᵧ=Vᵧ. The estimate works over every field and for every rational function, without a hidden limit argument.

Finally every nonzero prime contains Pₓ or Pᵧ because it contains x or y. Each quotient B/Pₓ and B/Pᵧ is a DVR with only two primes. Therefore the entire spectrum is exactly {(0),Pₓ,Pᵧ,m}; no additional nonzero or embedded prime is left unexamined. The explicit chains have length two and the two height-one primes are incomparable, proving all height and dimension claims.

### 3.5 Almost integrality and the adverse controls

The residue of h=x/(x+y) at (1,1) is T/(T+1), which is nonconstant in every characteristic. Thus h∉B. Nevertheless vₐ,ᵦ(h)=a−min(a,b)≥0, so xyhⁿ has positive value for every pair and every n≥0. The fixed nonzero multiplier xy proves almost integrality, hence failure of complete integral closure. It does not contradict the separately proved normality.

Without constant-residue restrictions, h and 1−h both lie in the valuation-ring intersection, are nonunits at weights on opposite sides, and sum to one. That intersection is not local. If one primitive pair (p,q) is omitted, set H=x^q/(x^q+y^p). At each retained pair, aq≠bp. One of H and 1−H has positive value and the other residue one. Both belong to the modified intersection, while weights with aq>bp and aq<bp prove each is a nonunit. Hence omission of **any one** positive rational slope destroys locality. Multiplying a weight pair by a positive integer changes neither its factor nor its positive ideal, so coprimality only normalizes the index set.

The source initially described this last argument as “slopes on both sides of p/q” after previously using r=b/a. The intended inequalities were correct but the reciprocal convention was ambiguous. At the parent's explicit authorization the reviewer replaced only that sentence by the exact inequalities aq>bp and aq<bp. `GOLDMAN_NOTATION_UPDATE.json` and `.diff` record the change from source SHA `5c8b228f46190a3a5fadbe948b833da1d3086a5193c0fe50b7eb6892a8b80f91` to the current SHA above. It is outside all formal statement/proof environments and changes no mathematical assertion or frozen report.

## 4. The dimension-two consequence and all counterexample features

The general corollary assumes a normal local domain (B,m) of dimension two, a nonzero d∈m with B[1/d]=Frac(B), and two distinct height-one primes p,q. Every nonzero prime contains d. Finite prime avoidance gives h∈m outside p∪q. Primes of B_h/dB_h correspond to nonzero nonmaximal primes of B avoiding h. Each has height one: a longer chain below it could be extended by m to contradict dimension two. They are pairwise incomparable, and p,q survive, so this spectrum is zero-dimensional and has at least two points.

A zero-dimensional affine spectrum is profinite, including for a nonreduced and non-Noetherian ring (Stacks Project, Tag 04MG). Two distinct points can be separated by a clopen set, so the closed overlap is disconnected. The proof does not assume it has only two points in the general corollary.

For A=B^sh, normality and being a domain persist, and B→A is faithfully flat (Tag 06DI). The ring A[1/d] is an ind-étale domain over the field B[1/d]. Each element comes from a finitely presented étale algebra over that field, which is a finite product of finite separable field extensions. A homomorphism from such a product to a domain selects a single field. Every nonzero element of A[1/d] is consequently invertible, so it equals Frac(A). This is an explicit field argument; normality alone is not being used to infer the Goldman property. Faithful flatness preserves the nonemptiness of each clopen piece after localization and quotient.

The already established Goldman-double proposition now applies. Its full proof was reread: glue two strictly local domain charts along the principal affine open U=D(h). The charts and the nonempty overlap are integral, giving a normal integral quasi-compact quasi-separated X, and the same regular element d on both charts gives a principal effective Cartier divisor Z.

For every étale sheaf of sets, sections on each strictly local chart and its closed quotient equal the corresponding closed geometric stalk (Tag 03QO). Two lifted sections that agree on the closed overlap have an open equality locus in U. This locus contains that nonempty closed overlap, while its complement can contain only the generic point because A[1/d] is a field. A nonempty open of an integral scheme contains the generic point, so the equality locus is all of U. This proves the full H₀ condition for arbitrary sheaves, not merely constant finite sheaves.

Strict-local acyclicity and Mayer–Vietoris (Tags 03QO and 0A50) give H¹(X,Λ)=0 and H¹(Z,Λ)=Γ(T,Λ)/Λ for every abelian group Λ. A two-part clopen partition embeds Λ in the latter quotient; difference of evaluations at a point in each part is a retraction. The independently reconstructed finite-cover classification, previously compared in `census_clean/TARGET_COMPARISON.md`, gives π₁(X)=1 and a split surjection π₁(Z)→Ẑ from this partition. Its entire current gluing proof was reread, including inverse-limit projections and their sections. The claimed full finite-cover input is not inferred merely from the H¹ calculation.

Nonseparatedness follows from the two chart maps, which agree on a dense proper open but not at their closed points. If X were separated, their equalizer would be closed, a contradiction. The local ring A has a nonzero prime below its maximal ideal by faithful-flat lifting of a surviving branch. If it were Noetherian, all nonzero primes would contain d. The finite minimal primes over d would have height one by the principal ideal theorem and would not be maximal. Choose an element of the maximal ideal outside their union; a height-one prime minimal over that element would also contain d and hence equal one of the excluded primes, a contradiction. This verifies the non-Noetherian conclusion as well.

For the explicit construction take d=xy and h=x+y. The complete spectrum shows h avoids both height-one primes and lies in m. It therefore provides the promised second counterexample construction. No claim that strict henselization preserves the exact original four-point spectrum is needed or made.

## 5. Primary literature and the precise priority limit

The construction proof is elementary and self-contained. Its relationship to existing literature was checked freshly as follows; exact access and reading limits are recorded in `GOLDMAN_SOURCE_CHECKS.tsv`.

**Classical Goldman terminology and exclusions.** Gilmer (1966), Lemma 3, proves the equivalence between a nonzero pseudoradical and a one-element localization giving the fraction field. The complete lemma proof was read. Theorem 1 states the Noetherian and Krull restrictions; its printed proof was read, noting that its Noetherian part cites an earlier theorem rather than reproving it. These classical results explain why the new two-dimensional example must lie outside the Noetherian/Krull classes; they do not rule out a normal local example. The source's direct prime-avoidance argument independently verifies the required non-Noetherian conclusion.

**Complete integral closure is a different condition.** Gilmer and Heinzer (1966), Proposition 4, with its complete printed proof, identifies the complete integral closure of a normal domain with nonzero pseudoradical as an intersection of rank-one valuation overrings. It does not say that the original domain already equals that complete integral closure, is a valuation ring, or has one height-one prime. The explicit almost-integral witness in the new proof prevents that conflation.

**Known constant-residue and valuation-set constructions.** Olberding (2017), Examples 3.10 and 4.6, were read in full. The first gives the single constant-residue pullback D+M_U, a local normal example over one DVR. The second uses a two-dimensional Prüfer G-domain with a unique nonzero nonmaximal prime; it does not itself give the new local two-branch spectrum. Their printed arguments refer to earlier valuation results, which were not all recursively read. Neither constant-residue pullbacks nor general valuation-intersection methods are claimed new here.

Heinzer et al. (2024), Theorem 1.2, gives a correspondence involving closed connected sets of dominating valuations and suitable integrally closed local overrings of a two-dimensional regular local ring. The complete theorem statement and its final proof on pp. 15–16 were read; that proof uses Theorems 1.1 and 4.3, whose complete underlying proofs are not claimed reread here. The original constructor disclosed that this viewpoint suggested using a connected weight parameter. The present locality proof directly checks all weight transitions and does not silently assume that its chosen valuation family satisfies the separate closedness hypotheses of that theorem.

**An unresolved older priority lead.** Dobbs, Fedder, and Fontana (1988), *G-domains and spectral spaces*, has a primary publisher abstract explicitly advertising two-dimensional essential G-domains. The abstract was freshly read. The author PDF endpoint and an alternative author-host endpoint both returned HTTP 503 in this check; the web PDF open also failed. The full construction was not read. Consequently this review makes no assertion about that paper's exact locality, normality or prime spectrum and no claim that the general existence phenomenon is first proved here. This is a material limitation on priority, although it does not affect the self-contained correctness of the ring under review.

The targeted search also returned a snippet from an earlier project manuscript despite an exclusion query. This source-aware reviewer was already exposed to the target; the snippet was not used as external mathematical evidence, and nothing from the search was sent to the fresh worker. The two earlier workers' recorded exposure boundaries remain unchanged.

No retrieved and fully checked primary source was identified with exactly this all-positive-weight constant-residue intersection and its four-prime calculation. This bounded search result is not a universal novelty certificate. The safe contribution statement is the explicit ring and complete direct verification of its asserted properties, together with the stated application, while crediting the established ingredients above and leaving the inaccessible older lead visible.

### References

Dobbs, D. E., Fedder, R., & Fontana, M. (1988). G-domains and spectral spaces. *Journal of Pure and Applied Algebra, 51*(1–2), 89–110. https://doi.org/10.1016/0022-4049(88)90080-1. Publisher abstract only in this review; full proof inaccessible.

Gilmer, R. W., Jr. (1966). The pseudo-radical of a commutative ring. *Pacific Journal of Mathematics, 19*(2), 275–284. https://msp.org/pjm/1966/19-2/pjm-v19-n2-p10-s.pdf. Exact checked locators: Lemma 3 and Theorem 1, pp. 278–279.

Gilmer, R. W., Jr., & Heinzer, W. J. (1966). On the complete integral closure of an integral domain. *Journal of the Australian Mathematical Society, 6*, 351–361. https://doi.org/10.1017/S1446788700004304. Exact checked locator: Proposition 4, p. 359.

Heinzer, W., Loper, K. A., Olberding, B., & Toeniskoetter, M. (2024). *Connectedness and integrally closed local overrings of two-dimensional regular local rings* [Preprint]. https://arxiv.org/abs/2406.10966. Exact checked locator: Theorem 1.2 and its final proof; not a complete-paper rereading.

Olberding, B. (2017). *On the topology of valuation-theoretic representations of integrally closed domains* [Preprint]. https://arxiv.org/abs/1710.01774. Exact checked locators: Examples 3.10 and 4.6.

The Stacks Project Authors. (2026). *The Stacks Project*. https://stacks.math.columbia.edu. Complete statements and printed proofs checked at Tags [04MG](https://stacks.math.columbia.edu/tag/04MG), [06DI](https://stacks.math.columbia.edu/tag/06DI), [03QO](https://stacks.math.columbia.edu/tag/03QO), and [0A50](https://stacks.math.columbia.edu/tag/0A50). Referenced subsidiary results were not all recursively reread.

## 6. Final bindings and census treatment

| Target | Statement SHA-256 | Complete proof SHA-256 |
|---|---|---|
| `proposition-explicit-normal-goldman-domain` | `60001e180eb9f864b9ab8d6c32a987d0c46741bd1e1fe4f355b6cf5ff7aa2796` | `902b1e7f5bd816cf50ce654c12662c86025df033971b9b65f8cfd8aeff15e3af` |
| `corollary-dimension-two-goldman-input` | `3db83d88594589ab343b0b166d4507fa6c05c90169863b29b975117dd42d3fe6` | `5d1319e4b3b57894519bce439fef2e62e9d0ad74bed54e8d084724fcf72bf8a4` |

The construction's census row may be COMPLETE, using the separate statement-only report at its real freeze and exposure boundary. The corollary's row is DERIVED_CONSEQUENCE, with its elementary argument, freshly checked standard inputs, the earlier independent double reconstruction, and the separately frozen full finite-cover proof explicitly listed. There is no new independent-corollary event. The older construction's literature exposure and two snippets remain recorded rather than being relabelled clean.

No frozen report was edited. The only authorized manuscript edit by this reviewer is the recorded omitted-weight notation clarification. The unrestricted integer-valued ring-scheme converse is unrelated and remains PARTIAL_OPEN; no Goldman result changes that gate.
