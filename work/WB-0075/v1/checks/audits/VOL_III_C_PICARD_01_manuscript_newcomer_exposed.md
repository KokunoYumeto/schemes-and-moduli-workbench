# Exposed newcomer and proof reading: the three manuscript questions

## 1. Result and attribution

**Result: the three manuscript proof discussions are mathematically sound at their stated scopes.** The exceptional-divisor proposition works over arbitrary fields, including imperfect fields; the semilinear criterion correctly detects the nilpotent and bijective parts; and the characteristic-zero spreading argument preserves the hypotheses and the cohomology maps needed for specialization. No unresolved proof gap was found in the final text read here.

This is a current **exposed newcomer/proof reading**, completed on 29 November 2026 by /root/scope_audit, **GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed**. The worker had the proof text, source references and the parent's observations about the negativity source. The worker also wrote the spreading subsection. Accordingly this record carries **no independent or blind-reproof credit**.

The final versions read are:

| File under papers/paper_01/ | Extent read | SHA-256 at completion |
|---|---|---|
| VOL_III_C_PICARD_01_manuscript.tex | All 150 lines, including the revised DVR coefficient paragraph at 53–65 | 3253ab50e9118c276fd43372db15c47a0dc63f51593d377db894b7364b4b7638 |
| VOL_III_C_PICARD_01_spreading.tex | All 165 lines after the final citation and finite-projective-complex clarification | 8cebd25a78727d2ca68d3f72246fc6a66547a283d07fe5ef700b5a86eb8f15d6 |
| VOL_III_C_PICARD_01.tex | The 161-line assembled source, including definitions, credit table and input order | c14c5a5a154bdc931ecf20700b36d4a97d87d30255791d83179b0c4b406caee2 |

The JSON version receipt accompanying this note hashes the primary inputs as well. This check concerns the complete two new source files in their assembled context. It does not claim a new reading of every proof in all the other input files, or a new visual review of the compiled 48-page paper; those remain separately recorded.

## 2. Does the section explain its purpose to a newcomer?

Yes. The opening distinguishes three historical proof steps from the final theorems they support. Each subsection supplies a precise mathematical statement before its proof. The exceptional-divisor statement explicitly concerns the divisor with all its coefficients, so a reader cannot confuse triviality of a line-bundle class with equality of divisors. The following paragraph correctly separates that valid classical step from the invalid general inference from geometric points and tangent spaces to group schemes.

The Frobenius subsection defines semilinearity, records the uncertainty in the transcription without pretending to resolve it, proves the version using iterates, and gives a two-dimensional counterexample to the first-kernel version. Its proposition states the stronger practical fact that one sufficiently high iterate suffices.

The spreading subsection states the characteristic-zero field and geometric-integrality assumptions explicitly. Its first paragraph says that the conclusion is already supplied by the known regular-target vanishing theorem, while this proof uses only that theorem's positive-characteristic case. Thus it is presented as a verified historical method rather than as a competing novelty claim.

The main source defines varieties, modifications and the torsion component of the Picard scheme before this section. The known/new table names these three manuscript steps and places them under the appropriate literature inputs. The input order is correct: manuscript.tex supplies the section and two subsections; spreading.tex supplies the third subsection; the next parent section is “Scope and further questions.” All proof labels and the backward reference to the infinitesimal counterexample have an intelligible purpose.

One nonessential editorial refinement remains possible: manuscript.tex:6–7 says that the Frobenius comparison needs “all sufficiently high kernels.” The lemma correctly says that a single stabilized iterate is enough. “A sufficiently high kernel (or all iterated kernels)” would align the introductory phrase exactly with the sharp formulation. The existing phrase is not a mathematical error.

## 3. Exceptional divisors: complete exposed check

### 3.1. Algebraically closed fields

The hypotheses are proper birational $f:X\to Y$ between proper normal integral varieties and a Cartier divisor $D$ supported, as a Weil divisor, on primes whose images have codimension at least two. The target is not assumed regular, and no step introduces that hypothesis.

Chow's lemma followed by normalization gives a normal projective variety $\widetilde X$ with a proper birational map $r:\widetilde X\to X$. Normalization is finite for a variety over a field, so projectivity is retained. The composite $g=f\circ r$ is projective: the graph of a morphism from a projective $k$-scheme to a separated $k$-scheme gives a closed immersion into a projective bundle over the target.

The support of $r^*D$ is contained in the inverse image of the support of $D$. Every prime divisor in this support maps into a subset of $Y$ of codimension at least two, so it is $g$-exceptional. This argument covers exceptional components newly introduced by $r$; it is not limited to strict transforms.

Pullback of an algebraically trivial line bundle is algebraically trivial; consequently pullback preserves tau equivalence. Kleiman's Theorem 6.3 supplies numerical triviality on the projective $\widetilde X$. The only implication needed is tau triviality implies numerical triviality. The proof of that implication was read in the opened TeX: powers reduce to algebraic equivalence; Euler characteristics are constant in the connected family; restriction to a complete integral curve and Riemann–Roch give degree zero.

Thus both $\widetilde D=r^*D$ and $-\widetilde D$ are $g$-nef. Theorem 1.6.34(i) of de Fernex–Ein–Mustaţă applies to each sign: every negative coefficient is exceptional, and the negative of the divisor is nef. Both signs are effective, forcing $\widetilde D=0$. Proper birational pushforward recovers $D$. This proves equality as a Weil divisor, and injectivity of Cartier-to-Weil on a normal integral scheme gives equality as a Cartier divisor.

No assumption on characteristic is inserted in this application. The opened source explicitly allows an algebraically closed ground field of arbitrary characteristic in this subsection.

### 3.2. Arbitrary-field descent, including inseparable constants

The manuscript deliberately does not assume geometric normality or even geometric reducedness. The reduction must therefore pass to the reduced irreducible components after algebraic closure and then normalize them. These are normal proper varieties over $\bar k$, with finite normalization maps.

Let $U\subset Y$ be the nonempty open over which $f$ is an isomorphism. Every irreducible component of $Y_{\bar k}$ meets $U_{\bar k}$, and every component of $X_{\bar k}$ meets the corresponding inverse image: the projection from an algebraic field extension is flat, and generic points of these components lie over the original generic point. The common dense open therefore pairs the components, and the corresponding reduced components have the same function fields. The dominant morphisms lift to their normalizations by the universal property of normalization. The lifted maps are birational. They are proper because their composites with the finite target-normalization maps are proper and those target maps are separated.

The pullback of a Cartier divisor to each normal component is defined. A local rational equation is nonzero in the function field of that component because the component dominates $X$; hence it remains a nonzero rational function on the normal integral source. Away from the inverse image of the original support it remains a unit. Its support therefore maps into the inverse image of $f(\operatorname{Supp}D)$.

Algebraic field extension preserves the dimensions of the components of a finite-type scheme and of its closed subsets. Finite normalization also preserves these dimensions. Consequently a subset with codimension at least two in $Y$ still has codimension at least two in every relevant normalized geometric component. The pulled-back divisors remain exceptional. Tau equivalence is preserved by scalar extension and by pullback to these components. The already proved algebraically closed case makes each pulled-back divisor zero.

It remains to detect original coefficients, rather than merely the line-bundle class. The revised manuscript paragraph gives the correct local argument. For a prime divisor $E\subset X$, choose a codimension-one branch $z$ above its generic point on one of the normalizations $Z$. Such a branch exists: algebraic base change is integral and faithfully flat, and a component above $E$ has codimension one; finite normalization has a point above its generic point, still of codimension one. Both local rings in

\[
\mathcal O_{X,E}\longrightarrow\mathcal O_{Z,z}
\]

are DVRs. The map is injective because $Z$ dominates $X$, and is local because $z$ lies over the generic point of $E$. If $\pi$ is a uniformizer on the left, its image is nonzero and belongs to the maximal ideal on the right. Thus $e=v_z(\pi)$ is a positive finite integer. Units and their inverses remain in the right-hand ring, so they retain valuation zero. Writing $a=u\pi^m$ gives

\[
v_z(a)=e\,v_E(a)\qquad(a\in k(X)^\times).
\]

The coefficient of the pullback is therefore $e$ times the original coefficient. Its vanishing forces the original coefficient to vanish. Applying this to every $E$ gives $D=0$.

This argument explicitly covers inseparable constant extensions and nonreduced geometric base changes. It does not require a smooth or geometrically normal original variety, and it does not silently assume an unramified valuation extension. The positive ramification index is exactly what is needed.

### 3.3. Primary negativity proof and source errors

The complete negativity subsection was read in the official author-hosted DFEM PDF at printed pp. 67–70, PDF pages 77–80. The proof reduces by a smooth alteration to a smooth source, proves the surface case from the negative-definite intersection matrix, then cuts by divisors to induct on dimension. Its arguments remain valid in arbitrary characteristic; the resolution invoked in the proof of the surface proposition is a surface resolution.

Three local source errors were identified or reconfirmed, without changing the theorem:

1. On printed p. 68, the heading “Proof of Theorem 1.6.36” is the proof of Theorem 1.6.34. Corollary 1.6.36 occurs later on p. 70.
2. In the same page's replacement paragraph, the restriction denoted $f^*(D)$ on $g^{-1}(X\setminus X_0)$ must be $g^*(D)$, since $D$ is a divisor on $X$ and $g:\widetilde X\to X$.
3. On printed p. 69, the last sentence of condition beta has missing negations. For a general hyperplane $W$ in dimension $n$, the prime $D_i\cap W$ is exceptional for $f|_W$ exactly when $\dim f(D_i)\le n-3$. Equivalently it is **not** exceptional exactly when $D_i$ is **not** $f$-exceptional or $\dim f(D_i)=n-2$. The displayed dimension formulas immediately preceding that sentence prove this corrected alternative. The first paragraph on p. 70 uses the corrected alternative: nonexceptional restricted components either already have nonnegative coefficient or are the dimension-$n-2$ image case proved earlier in the induction.

The published theorem/corollary locators remain the correct locators. The new manuscript proof does not repeat or rely on the erroneous wording. These are scoped source observations, not a claim that the negativity lemma fails.

## 4. Frobenius comparison: complete exposed check

### 4.1. Stabilized decomposition

Over a perfect field, kernels and images of a semilinear endomorphism are $k$-subspaces. Rank-nullity holds after twisting scalar structure. The ascending kernels stabilize by the dimension of the vector space, and once two consecutive kernels agree all subsequent ones agree. If $r$ is at least the dimension, then

\[
V=\ker F^r\oplus\operatorname{im}F^r.
\]

Indeed, if $x=F^r(y)$ and $F^r(x)=0$, then $y\in\ker F^{2r}=\ker F^r$, so $x=0$; the dimensions of the two summands add to $\dim V$. On the image summand, $F$ is injective and hence bijective, while the kernel summand is nilpotent. A map commuting with $F$ preserves both summands. This justifies the manuscript's functoriality and its uniform bound $r\ge\max(\dim V,\dim W)$.

The kernel-isomorphism hypothesis therefore controls precisely the nilpotent summands. No assumption that $u$ is initially injective is needed.

### 4.2. Fixed vectors span the bijective summand

The stated fixed-span assertion is stronger than the printed statement of Stacks Lemma 59.63.3, Tag 0A3L, which gives the dimension bound for the fixed space and surjectivity of $F-1$. It is nevertheless supplied by the **proof** of that lemma, exactly as the manuscript says.

The full proof at source lines 9640–9689 was read. For bijective $F$ in dimension $n$, the matrix is invertible and the equation $F(v)-v=w$ is equivalent to equations

\[
x_j^p-\sum_i b_{ij}x_i=c_j.
\]

The quotient algebra has the monomial basis with all exponents less than $p$, so it has dimension $p^n$. Its Jacobian matrix is the invertible matrix $-B$, so it is finite étale; over algebraically closed $k$, it has exactly $p^n$ points. In particular, $F$ has exactly $p^n$ fixed vectors.

Let $S$ be the $k$-span of all fixed vectors. If $s=\sum_i a_i v_i$ with $F(v_i)=v_i$, then $F(s)=\sum_i a_i^p v_i$ and $F^{-1}(s)=\sum_i a_i^{1/p}v_i$. Thus $S$ is stable under both maps, and $F|_S$ is bijective. Its fixed vectors are exactly those of $V$, since all fixed vectors were included in its span. The same count on $S$ gives $p^{\dim S}=p^n$. Hence $S=V$. The fixed space has $\mathbf F_p$-dimension $n$; an $\mathbf F_p$-basis consists of $n$ vectors spanning the $n$-dimensional $k$-space, so it is a $k$-basis. This establishes the asserted scalar-extension isomorphism without circularity.

A nilpotent semilinear endomorphism has no nonzero fixed vector. Therefore the fixed-vector comparison controls exactly the bijective summands. Combining the two comparisons proves that $u$ is an isomorphism. Algebraic closedness is used in the fixed-vector count; perfectness alone would not suffice for that claim as stated.

### 4.3. First-kernel counterexample

For $F_W(ae_1+be_2)=b^p e_1$, the equation $F_W(v)=v$ gives $b=0$ and then $a=0$. Thus the fixed space of $W$ is zero, as is that of $V=ke_1$ with $F_V=0$. Both first kernels equal $ke_1$, and the inclusion commutes with Frobenius. However $F_W^2=0$ on the two-dimensional $W$, so the second kernel comparison is $V\to W$ and is not surjective. Every stated property is correct.

The lemma and example distinguish the two mathematical readings of the uncertain manuscript exponent; they do not settle the palaeography, and the prose correctly avoids claiming that they do.

## 5. Characteristic-zero subsection in context

The entire final spreading proof was reread. Its complete source-by-source proof is in VOL_III_C_PICARD_characteristic_zero_spreading_audit.md; this record confirms its readability and compatibility with the assembled section.

The main transitions are all explicit: perfectness gives the geometric generic hypotheses; finite-presentation descent includes the isomorphism locus; flatness and fibre-openness retain the hypotheses; nonemptiness of the open is enforced in every fibre; bounded projective cohomology complexes are split after a finite localization; generic injectivity is obtained without characteristic-zero vanishing; a full-column minor makes the cokernel free; and a closed point of the final finite-type arithmetic base has positive-characteristic residue field. The positive-characteristic theorem is invoked only after every fibre hypothesis has been checked.

The proof distinguishes the finitely generated field $K_0$ from the original possibly very large field $k$. It justifies extension back to $k$ by the same canonical base-change maps used for the finite-field fibre. Its handling of source rank zero avoids an empty-minor convention. Nothing assumes projectivity or resolution of singularities. No enlargement from the stated proper geometrically integral scope to all noetherian schemes is claimed.

There is no circularity with the known all-characteristic vanishing theorem: the subsection explicitly uses only its positive-characteristic case, and the generic injection uses only $f_*\mathcal O=\mathcal O$ and Leray. The attribution of the conclusion as already known is clear.

## 6. Opened sources and exact reading boundaries

| Source | Exact locator read | Scope of present reading |
|---|---|---|
| Supplied cote 29 transcription | scan 071, all 60 lines; scan 072, all 43 lines; scan 073, all 38 lines | Full pages read; exceptional-divisor passage is 071:45–60 and 072:4–11; uncertain iterate is 072:28–39 and 073:10–26. |
| DFEM, Vanishing theorems and singularities in birational geometry | Printed pp. 67–70, PDF pages 77–80; §1.6.4, Theorem 1.6.34, Proposition 1.6.35, Corollary 1.6.36 | Complete negativity subsection statement/proof read, with the three corrections recorded above. Source outside this subsection not claimed fully read. |
| Kleiman 2005 primary TeX | main.tex:4059–4075, 4085–4116, 4117–4155 and 4169–4170 | Definition, complete Theorem 6.3 statement and the used implication tau trivial implies numerical trivial read. The full proof of every equivalence is not claimed reread here. |
| Official Stacks snapshot | base/stacks/source/etale-cohomology.tex:9640–9689, Tag 0A3L | Full statement and proof read. |
| Spreading sources | Exact EGA and Stacks locators in the separate spreading audit and its 23-source receipt | The required sources were opened and read in the same assignment; this note does not duplicate or inflate those reading claims. |

The companion version receipt records hashes for these files, the two manuscript subsections and the assembled source. The current actor metadata in the spreading audit and receipt has been normalized to the exact name requested by the parent. Historical quoted checking attribution was preserved verbatim.

## 7. Completion

The revised arbitrary-field DVR paragraph has been read after the parent's edit and is sound. The fixed-span argument and the corrected negativity-source induction have been checked in detail. The optional introductory wording refinement is nonblocking. No manuscript file was edited during this additional read. The current record is ready for the paper's exposed-check log; it must not be listed as an independent reproof.
