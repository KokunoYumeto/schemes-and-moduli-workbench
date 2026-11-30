# Reduced-base non-fullness of crystalline Dieudonné theory

Audit by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026.
Type: targeted full proof check, after reading the source proof. This is **not** a statement-only independent re-proof.

## Publication conclusion

The reduced two-plane counterexample in `E:RESEARCH_SA17:B:crystal-counterexamples` is supported by the argument below, including characteristic two. Its finite PD detector `E:RESEARCH_SA17:B:finite-PD` has also been rerun exhaustively at (p=2,3). No fault was found in these two proofs. A fresh worker still needs to attack the main statement without reading this audit or the source proof. The remainder of SA17 Part B is not certified by this audit.

The historical question is Grothendieck's **tentative** full-faithfulness question, cote 129, scan 114, item II. The transcription says he considers the possibility of full faithfulness; it does not assert a proved theorem. State this in original words and do not reproduce the manuscript quotation.

The nonreduced example over \\(\mathbf F_p[x,y]/(x,y)^2\\) is classical: Lau, *Divided Dieudonné crystals*, arXiv:1811.09439v2, Remark 3.4, cites Berthelot–Ogus. The Stacks project, Example 60.22.1, Tag **07LJ**, gives the torsion scalar. Neither opened source gives the reduced two-plane construction. The attachment's placement row independently distinguishes that extra construction from the 07LJ example. Searches found no exact published match, but this does not justify an absolute priority claim.

The correction to 07LJ at (p=2) is an elementary omitted cross term. It belongs in the proof because it is needed to include (p=2), and in the edition/Stacks correction record; it is not a separate main theorem.

## Clean main statement

For every prime (p), set
\[
 R=\mathbf F_p[a,b,c,d]/(ac,ad,bc,bd),\qquad X=\operatorname{Spec}R.
\]
The ordinary contravariant crystalline Dieudonné functor on (p)-divisible groups over (X), with target finite locally free crystals endowed with (F,V) satisfying (FV=VF=p), is not full. More precisely,
\[
 \operatorname{Hom}_X(\mathbf Q_p/\mathbf Z_p,\mu_{p^\infty})=0,
\]
whereas the crystalline Hom group in the corresponding contravariant direction is nonzero. The scheme (X) is reduced and of finite type over \\(\mathbf F_p\\). The same failure holds over (R[t_1,t_2,\ldots]), a reduced nonnoetherian ring.

This statement concerns ordinary Dieudonné crystals. It makes no negative assertion about Lau's divided Dieudonné crystals or other strengthened targets.

## Complete proof of the reduced-base statement

Let (P=\mathbf Z_p[a,b,c,d]), let (J=(p,ac,ad,bc,bd)), and let (D\) be the (p)-adically completed divided-power envelope of (J\), relative to the canonical divided powers on (p\mathbf Z_p\). Write \\(\gamma_n\\) for its divided powers and put
\[
 A_1=\gamma_p(ac)\gamma_p(bd),\qquad
 A_2=\gamma_p(ad)\gamma_p(bc),\qquad \tau=A_1-A_2.
\]

**Torsion.** Divided-power homogeneity gives
\[
 c^p\gamma_p(bd)=\gamma_p(bcd)=d^p\gamma_p(bc).
\]
Multiplying this equality by (a^p\) and using (p!\gamma_p(z)=z^p\) shows (p!A_1=p!A_2\). Since ((p-1)!\) is a unit in \\(\mathbf Z_p\\), (p\tau=0\).

**Horizontality.** The coefficient of (da\) in the divided-power differential (d\tau\) is
\[
 \frac{a^{p-1}}{(p-1)!}
 \bigl(c^p\gamma_p(bd)-d^p\gamma_p(bc)\bigr)=0.
\]
The coefficients of (db,dc,dd\) vanish by the same homogeneity identity with the variables permuted. Thus (d\tau=0\). The affine crystalline de Rham comparison, Stacks Proposition 60.21.3, Tag **07LG**, identifies \\(\ker(D\to\Omega^1_D)\\) with the global sections of the crystalline structure sheaf in this polynomial presentation. Therefore \\(\tau\\) is a global crystalline scalar. This use of 07LG does not require (D\) to be (p)-torsion free.

**Frobenius.** Use the lift on (P\) which fixes \\(\mathbf Z_p\\) and raises the four variables to their (p\)-th powers. It induces \\(\varphi\\) on (D\). For a divided-power element (z\), homogeneity and (z^p=p!\gamma_p(z)\) imply
\[
 \gamma_p(z^p)=z^{p(p-1)}\gamma_p(z)
               =(p!)^{p-1}\gamma_p(z)^p.
\]
Consequently
\[
 \varphi(\tau)=(p!)^{2p-2}(A_1^p-A_2^p).
\]
The difference in parentheses is divisible by \\(A_1-A_2=\tau\\), and the preceding scalar coefficient is divisible by (p\), including (p=2\). Hence \\(\varphi(\tau)=0=p\tau\\).

**Nonvanishing.** The finite divided-power algebra constructed and verified in the next section admits a map from (P\) sending
\[
 (a,b,c,d)\longmapsto(x,y,x,y).
\]
It sends (J\) into its divided-power ideal (K\) and respects the divided powers of (p\). The universal property therefore yields (D\to B_p\), since (pB_p=0\). The image of \\(\tau\\) is
\[
 \gamma_p(x^2)\gamma_p(y^2)-\gamma_p(xy)^2=uv\ne0.
\]
Thus \\(\tau\ne0\\).

**Dieudonné operators.** In the contravariant normalization,
\[
 \mathbb D(\mu_{p^\infty})=(\mathcal O_{\rm cris},F=p,V=1),\qquad
 \mathbb D(\mathbf Q_p/\mathbf Z_p)=(\mathcal O_{\rm cris},F=1,V=p).
\]
With the usual Frobenius twists in the domains and codomains of (F,V\), both compatibility equations for multiplication by \\(\tau\\) are exactly \\(p\tau=\varphi(\tau)\\). Therefore this multiplication is a nonzero morphism of ordinary Dieudonné crystals.

**No corresponding group map.** The defining ideal of (R\) is ((a,b)\cap(c,d)\), an intersection of two prime ideals. Hence (R\) is reduced. Every (p^n\)-th root of unity over (R\) equals (1\), since ((z-1)^{p^n}=0\) implies (z-1=0\). A map from a constant cyclic group to \\(\mu_{p^n}\\) is determined by the image of its standard generator, so every such group map is zero. Passing through the levels proves the stated zero Hom group for (p\)-divisible groups. The nonzero crystal morphism cannot be induced by a group morphism.

**Polynomial extension.** Polynomial extension preserves reducedness. The ascending chain ((t_1)\subset(t_1,t_2)\subset\cdots\) proves nonnoetherianity. Base-change the nonzero crystal map to (R[t_1,t_2,\ldots]\). Evaluation at (t_i=0\) is a retraction, so its pullback is still nonzero. The reducedness argument again makes the group Hom zero. This proves the nonnoetherian variant.

## Finite detector, all primes including two

Let
\[
 B_p=\mathbf F_p[x,y,u,v]/(x^3,x^2y,xy^2,y^3,xu,yu,xv,yv,u^2,v^2),
 \quad K=(x^2,xy,y^2,u,v).
\]
The monomials (1,x,y,x^2,xy,y^2,u,v,uv\) form a basis; in particular (uv\ne0\). Write
\[
 z=\alpha x^2+\beta xy+\chi y^2+\delta u+\epsilon v+\zeta uv.
\]
Define all divided powers by the generating polynomial
\[
 \sum_{n\ge0}\gamma_n(z)T^n=
 (1+\alpha x^2T+\alpha^puT^p)(1+\beta xyT)
 (1+\chi y^2T+\chi^pvT^p)
 (1+\delta uT)(1+\epsilon vT)(1+\zeta uvT).
\]
Equivalently its positive part is
\[
 zT+\delta\epsilon uvT^2+(\alpha^pu+\chi^pv)T^p
 +(\alpha^p\epsilon+\chi^p\delta)uvT^{p+1}
 +\alpha^p\chi^puvT^{2p}.
\]
Coefficients at coinciding indices are added. Thus at (p=2\),
\[
 \gamma_2(z)=\alpha^2u+\chi^2v+\delta\epsilon uv,
 \qquad\gamma_4(z)=\alpha^2\chi^2uv.
\]

Here is a check of every axiom, independent of a claimed existence theorem for \\(\gamma_p\\).

1. Normalization is immediate. Each of the six factors is multiplicative under addition of its coefficient: the relevant square and mixed products within that factor are zero, and ((s+t)^p=s^p+t^p\). The product polynomial therefore proves all additive identities, including indices above the support.
2. Write (r=r_0+r_1x+r_2y+k\), (k\in K\). Since (xK=yK=0\), multiplication by (r\) scales the first five coefficients of (z\) by (r_0\); only the (uv\)-coefficient acquires another term. All \\(\gamma_n\\), (n\ge2\), are independent of that coefficient. For odd (p\), (r^p=r_0^p\); for (p=2\), (r^2-r_0^2\) is in the span of (x^2,y^2\), which annihilates (u,v,uv\). Terms supported on (uv\) are scaled by (r_0^n\). These identities prove \\(\gamma_n(rz)=r^n\gamma_n(z)\\) for every (n\).
3. The only potentially nonzero products of positive divided powers, up to interchanging indices, have ((i,j)=(1,1),(1,p),(p,p)\). Their respective values are (2\delta\epsilon uv\), ((\delta\chi^p+\epsilon\alpha^p)uv\), (2\alpha^p\chi^puv\). The binomial coefficients at the relevant sums reduce to (2,1,2\). All remaining splits of supported indices have zero binomial coefficient modulo (p\). For example this follows by taking coefficients of ((1+T)^p=1+T^p\) and ((1+T)^{2p}=(1+T^p)^2\); at index (p+1\), use ((1+T)^{p+1}=(1+T^p)(1+T)\). This verifies \\(\gamma_i(z)\gamma_j(z)=\binom{i+j}{i}\gamma_{i+j}(z)\\), with the coinciding-index case (p=2\) included.
4. For (m,n\ge2\), the only potentially nonzero iterated divided power is \\(\gamma_2(\gamma_p(z))=\alpha^p\chi^puv\\). The coefficient ((2p)!/(2!(p!)^2)\) equals (1\) modulo (p\), including (p=2\). For odd (p\), the reversed pair ((m,n)=(p,2)\) has coefficient divisible by (p\) and both sides vanish. If (mn=p+1\), both factors are less than (p\), and the required composition coefficient is divisible by (p\). There are no other supported products (mn\) for (m,n\ge2\); all remaining iterates and right-hand sides are zero. This proves the composition axiom.

The divided powers are nilpotent: (K^3=0\), and the displayed product list shows that nonzero products have total weight at most (2p\). Finally \\(\gamma_p(x^2)=u\\), \\(\gamma_p(y^2)=v\\), \\(\gamma_p(xy)=0\\), as needed.

At (p=2\) omission of the term \\(\delta\epsilon uv\\) violates additivity on (u+v\): \\(\gamma_2(u+v)-\gamma_2(u)-\gamma_2(v)=uv\\). This defect is present both in the attached Stacks snapshot and the public Tag 07LJ opened on 30 November 2026. The theorem of the example survives the correction.

## Source and check record

Primary sources opened and matched:

- Grothendieck, cote 129, scan 114: original tentative question, transcription of record supplied in the attachment.
- Stacks project, Proposition 60.21.3, Tag 07LG, and its polynomial-presentation hypotheses; attached `crystalline.tex`, plus public tag page. This supplies the affine crystalline comparison only.
- Stacks project, Example 60.22.1, Tag 07LJ: classical nonreduced torsion example and finite detector. The omitted (p=2\) term is repaired above.
- Eike Lau, *Divided Dieudonné crystals*, arXiv:1811.09439v2, Section 3, especially Lemma 3.2 and Remark 3.4; supplied machine-readable LaTeX opened. Section 3 fixes the ordinary and filtered targets, and Remark 3.4 explicitly records classical non-fullness over the nonreduced ring. Publisher metadata was opened: DOI 10.1515/crelle-2026-0072, online 22 September 2026.

Rerun: `logs/finite_PD_detector_rerun.json`. At (p=2\): all 512 scalars and 64 ideal elements; 131,072 scalar identities and 16,384 additive identities. At (p=3\): all 19,683 scalars and 729 ideal elements; 86,093,442 scalar identities and 3,188,646 additive identities. The program also checks the product, composition, normalization, nilpotence, and all three original presentation images. This is a rerun of the attached computation, not a newly independent implementation. The preceding symbolic proof covers all primes.

No external source, scan, or unmodified source attachment is included in this audit output.
