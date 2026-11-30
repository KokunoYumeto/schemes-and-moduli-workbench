# Paper V: cofiniteness and parafactoriality source audit

**Date:** 29 November 2026.  
**Worker:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed; agent ega_audit.  
**Audited source identity:** E:RESEARCH_SA22:thm:B3-sga2.  
**Return read:** RESEARCH_SA22/RESEARCH_SA22/sections/part_b.tex:2331–2392, complete statement and proof.  
**Outcome:** the polynomial counterexample is correct in every characteristic; the parafactoriality and factoriality conclusions are established SGA 2 theorems and must retain that credit. This is a proof review after reading the source proof, not a blind independent re-proof.

## 1. Primary sources actually opened

Hartshorne's original article was downloaded from the public Göttingen volume scan. Printed pages 145, 147, 148, 149, 150, and 151 were rendered and inspected as page images. In particular, the complete statement and proof of Section 3, from the bottom of p. 149 through the end of p. 151, were read. The volume PDF has nine preliminary pages: printed p. 145 is PDF page 154. A twenty-page article extract and the rendered pages remain in research_cache/paper05/, outside deliverables.

The publisher's article page separately verifies:

> Hartshorne, R. (1970). Affine duality and cofiniteness. Inventiones Mathematicae, 9, 145–164. https://doi.org/10.1007/BF01404554

The title, author, year, volume, and pagination agree with the first original page. The DOI ends in **4554**, not 4584.

The fresh SGA 2 author TeX was read at the following exact units:

- XI 3.1–3.7: categorical definition, the full-faithfulness/depth criterion, local characterization, and completion descent.
- XI 3.8–3.11: divisor-class and factoriality criteria, including the whole proof of XI 3.10.
- XI 3.13–3.14: complete statements; the full proof of Corollary 3.14.
- XI 3.16–3.17 and the following proof of XI 3.13(ii): the complete displayed proof units were opened.
- XIII 1.1: the complete conjecture, its attribution footnote, and its explanatory paragraph; XIII 1.2 was also read to distinguish its additional completeness hypothesis.

Cache integrity:

- Hartshorne article extract: SHA-256 47f3bf260dccf25beb6ef46338ac18ca0bfd827a0a697f099ba9e0933a16e8fe.
- SGA 2 TeX: SHA-256 c2f899e92a904e312b550c6452a117ff23d30af984b2254a0961d2df0dacd042.
- SGA locators in smf_doc-math_4_01.tex: XI 3.1–3.7 at 3654–3704; XI 3.8–3.11 at 3744–3783; XI 3.13–3.14 at 3806–3826; XI 3.16–3.17 and the proof of XI 3.13(ii) at 3850–3883; XIII 1.1 at 4801–4816.

## 2. Exact statement of the finiteness question

SGA 2 XIII 1.1 takes a finite module \(M\) over a Noetherian ring \(A\), optionally restricted to a quotient of a regular ring, and an arbitrary ideal \(J\). It asks for finite generation of
\[
 \operatorname{Hom}_A(A/J,H^i_J(M)).
\]
There is no completion hypothesis in the conjecture itself. The surrounding discussion motivates adic duality, but the separate affine-duality conjecture XIII 1.2 explicitly adds regularity and \(J\)-adic completeness. These hypotheses must not be imported into XIII 1.1.

The old use of “\(J\)-cofinite” in XIII 1.1 means the displayed Hom condition. Hartshorne's later question on p. 148 uses finite generation of every \(\operatorname{Ext}^j_A(A/J,N)\), together with support in \(V(J)\). The polynomial example fails already for Hom and hence also fails the stronger condition. The paper should state the actual Hom condition rather than relying on the varying terminology.

## 3. Hartshorne's original example and the polynomial variant

Hartshorne's Section 3 uses
\[
 A_{\mathrm H}=k[x,y][[u,v]],\qquad J=(u,v),\qquad
 M_{\mathrm H}=A_{\mathrm H}/(xu+yv).
\]
He computes \(H^2_J(A_{\mathrm H})\) by its negative \(u,v\) monomials, then takes the cokernel of multiplication by \(xu+yv\). He exhibits infinitely many independent classes killed by \((x,y,u,v)\), proving that the Hom module is not finite. This is explicitly connected to SGA 2's question in the article and in the SGA 2 attribution footnote.

The return and Paper V replace the power-series base by
\[
 A=k[u,v,x,y],\qquad R=A/(ux-vy),\qquad I=(u,v).
                                                               \tag{1}
\]
This is a polynomial form of the same obstruction, not a new refutation of the conjecture. After changing the sign of \(y\), Hartshorne's class with index \(n+1\) corresponds, up to \((-1)^n\), to the class \(e_n\) below. The ambient rings differ, so the exact published example should not be silently identified with (1). The direct polynomial proof avoids any unproved comparison under completion.

### Complete check of the polynomial calculation

The two-element Čech complex gives
\[
 H^2_I(R)=R_{uv}/(R_u+R_v).
\]
For \(n\ge0\), put \(e_n=[x^n/(uv^{n+1})]\). In \(R_{uv}\), the relation \(ux=vy\) gives
\[
 ue_n=\left[\frac{x^n}{v^{n+1}}\right]=0,\qquad
 ve_n=\left[\frac{y^n}{u^{n+1}}\right]=0,
\]
\[
 xe_n=\left[\frac{y^{n+1}}{u^{n+2}}\right]=0,\qquad
 ye_n=\left[\frac{x^{n+1}}{v^{n+2}}\right]=0.
                                                               \tag{2}
\]
The representatives on the right belong respectively to \(R_v,R_u,R_u,R_v\). These identities remain valid at \(n=0\) and in characteristic two.

The homomorphism
\[
 R\longrightarrow k[a,b,c,d],\qquad
 (u,v,x,y)\longmapsto(ac,ad,bd,bc)
                                                               \tag{3}
\]
is injective. Indeed the image has transcendence degree three: \(ac,ad,bd\) have linearly independent integral exponent vectors, while the fourth generator equals their quotient in the fraction field. The kernel from the polynomial ring \(A\) is therefore a height-one prime containing \(ux-vy\). This polynomial is primitive and linear in \(x\), hence irreducible over the unique factorization domain \(k[u,v,y]\); its prime principal ideal is that kernel.

Within the Laurent polynomial ring, the representative of \(e_n\) becomes
\[
 a^{-n-2}b^n c^{-1}d^{-1}.
                                                               \tag{4}
\]
Every monomial of \(R_u\) has nonnegative \(d\)-exponent; every monomial of \(R_v\) has nonnegative \(c\)-exponent. Each monomial (4) has both exponents negative, and the monomials are distinct as \(n\) varies. Laurent monomials are a \(k\)-basis, so no nonzero finite linear combination of (4) belongs to \(R_u+R_v\). This proves nonvanishing and linear independence without relying on an implicit assertion about a quotient's monomial basis.

Let \(N=\operatorname{Hom}_A(A/I,H^2_I(R))\), identified with the \(I\)-annihilator. Equations (2) put all \(e_n\) in its \(\mathfrak m\)-annihilator, for \(\mathfrak m=(u,v,x,y)\). If \(N\) were finite over the Noetherian ring \(A\), then this annihilator would be a finite submodule; since it is killed by \(\mathfrak m\), it would be finite-dimensional over \(A/\mathfrak m=k\). The independent classes contradict this. Every step of the polynomial proof passes.

## 4. Parafactoriality: exact definition and known results

For a locally Noetherian pair \((X,Z)\), SGA 2 XI 3.1 defines parafactoriality through restriction of invertible modules on every open subset, with **all module homomorphisms**. The local characterization in XI 3.5 is
\[
 A\text{ parafactorial}
 \quad\Longleftrightarrow\quad
 \operatorname{depth}A\ge2
 \ \text{ and }\ 
 \operatorname{Pic}(\operatorname{Spec}A\setminus\{\mathfrak m\})=0.
                                                               \tag{5}
\]
For a local spectrum, a global restriction equivalence is sufficient: an open subset containing the closed point is the entire spectrum, while an open subset missing it is already contained in the puncture. Thus the Paper V definition using this one restriction functor is exact.

The depth condition expresses full faithfulness. Restriction on homomorphisms between trivial line bundles is \(A\to\Gamma(U,\mathcal O_U)\); its isomorphism is equivalent to the vanishing of the two lowest local cohomology modules, hence depth at least two. Essential surjectivity contributes the Picard condition. Merely saying that every line bundle extends, or discussing only its isomorphism class, would omit part of the definition.

The exact established results are:

1. **XI 3.10:** a Noetherian local ring of dimension at least two is factorial if and only if it is parafactorial and all its nonmaximal localizations are factorial. In particular a factorial local domain of dimension at least two is parafactorial.
2. **XI 3.13(i):** a regular Noetherian local ring is factorial; the source credits Auslander–Buchsbaum. Therefore it is parafactorial in dimension at least two.
3. **XI 3.13(ii):** every Noetherian local complete-intersection ring of dimension at least four is parafactorial.
4. **XI 3.14 (Samuel's conjecture):** a Noetherian local complete intersection is factorial if each localization \(A_{\mathfrak p}\) with \(\dim A_{\mathfrak p}\le3\) is factorial.

No initial normality, domain, excellence, equal-characteristic, or algebraically closed residue-field hypothesis is added to the last two statements. In the fourth assertion the source's parenthetical localization condition is decisive; reproducing only its potentially confusing phrase about codimension is unnecessary.

The source's proof of XI 3.14 is induction on dimension, using stability of the complete-intersection property under localization and XI 3.10 after applying XI 3.13(ii). Since it is already the published proof, the paper correctly cites this theorem rather than presenting the same induction as new work.

The dimension bound in the factorial-to-parafactorial implication cannot be suppressed. For the DVR \(A=k[[t]]\), multiplication by \(t^{-1}\) on its puncture is a module homomorphism which does not extend to \(A\). Also multiplication by \(t\), although extending as a module homomorphism, does not extend as an automorphism. The added boundary explanation correctly distinguishes these two categorical claims.

## 5. Source-text caveat outside the paper's dependency

The literal SGA 2 TeX of XI 3.17(e) prints a condition at closed points of \(X\) lying in \(Y\), whereas the following use of XI 3.12 concerns points outside a neighborhood of \(Y\). The proof of XI 3.13(ii) verifies parafactoriality at all the relevant punctured closed points, and the final theorem is cited directly in its established scope. No new correction to XI 3.17 is certified here without a separate original-page comparison. This caveat is not a defect in the stated Paper V parafactoriality theorem and should not be expanded into a new unverified erratum.

## References and source URLs

Grothendieck, A. (2005). *Cohomologie locale des faisceaux cohérents et théorèmes de Lefschetz locaux et globaux (SGA 2)* (Y. Laszlo, Ed.; Documents Mathématiques, Vol. 4). Société Mathématique de France. Original seminar 1962; original book edition 1968. https://arxiv.org/abs/math/0511279 .

Hartshorne, R. (1970). Affine duality and cofiniteness. *Inventiones Mathematicae, 9*, 145–164. https://doi.org/10.1007/BF01404554 . Publisher metadata: https://link.springer.com/article/10.1007/BF01404554 . Public original volume scan: https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0009/PPN356556735_0009.pdf .
