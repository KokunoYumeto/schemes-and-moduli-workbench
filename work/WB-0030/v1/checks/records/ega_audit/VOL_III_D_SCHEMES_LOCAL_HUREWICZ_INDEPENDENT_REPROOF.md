# Independent reconstruction: local Hurewicz assertions for finite cones

## Event and scope

**Date:** 29 November 2026.  
**Worker:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed; agent ega_audit.  
**Existing identity:** E:RESEARCH_SA22_run2:B:local-Hurewicz.  
**Result:** the counterexample and every quantified clause of the finite-cone replacement in the statement packet are proved.

The only target input opened for this reconstruction was VOL_III_D_SCHEMES_statement_packet_local_hurewicz.md, SHA-256 c30bb8fee969e388950065d175b9e803725bc534609cd5f46b3d701d3a15feb9. The earlier local-Hurewicz proof in RESEARCH_SA22_run2/RESEARCH_SA22/sections/part_B.tex:3344–3391 was not opened. No prior triangulation, proof, or checking outcome was supplied in the packet. The argument below was derived from its statements and conventions, then checked against standard background. This is a statement-only, same-model mathematical reconstruction, not an assertion of independence from all possible model training data, formal verification, or a second human referee.

The exact historical wording and scope of SGA 2 XIII §6, Conjecture A, are being checked separately by the parent. This record verifies the mathematical assertion supplied in the packet; it does not promote that historical comparison to checked status.

## 1. The local calculations and their indices

Let \(L\) be a nonempty connected finite polyhedron, let
\[
 X=cL=(L\times[0,1])/(L\times\{0\}),\qquad Y=\{v\},
\]
and write \(q\) for the quotient map. For \(0<\epsilon<1\), put
\[
 U_\epsilon=q(L\times[0,\epsilon)).
\]
These are open neighborhoods of \(v\), cofinal among all such neighborhoods. Indeed, if \(W\) contains \(v\), then \(q^{-1}(W)\) is open and contains the compact set \(L\times\{0\}\); finitely many product neighborhoods covering this set supply a common positive \(\epsilon\) with \(L\times[0,\epsilon)\subset q^{-1}(W)\).

Each \(U_\epsilon\) contracts radially to \(v\), whereas \(U_\epsilon\setminus\{v\}=L\times(0,\epsilon)\) deformation retracts onto \(L\). Fix a point of \(L\), and transport basepoints along its radial segment. Under the projections onto \(L\), every inclusion between two punctured cone neighborhoods induces the identity on the corresponding homotopy group of \(L\). Thus the inverse system in the packet is constant under these compatible identifications:
\[
 \pi_i^Y(X,v)\cong\pi_{i-1}(L)\qquad(i\ge2).             \tag{1}
\]
The stipulated nonemptiness and connectedness conditions in the lower degrees hold. Consequently, for \(n\ge3\),
\[
 \operatorname{prof\,hpt}_{Y}(X)\ge n
 \quad\Longleftrightarrow\quad
 L\text{ is }(n-2)\text{-connected}.                   \tag{2}
\]

Constant-sheaf and singular cohomology agree naturally on \(U_\epsilon\) and its punctured subspace: these spaces are metrizable, paracompact, and locally contractible. A source proof of exactly the needed comparison is Mustaţă's author-hosted note, Theorem 0.1. The long exact sequence for sections with support in \(\{v\}\), together with contractibility of \(U_\epsilon\), gives
\[
 H^i_{\{v\}}(U_\epsilon,\mathbb Z)
 \cong\widetilde H^{i-1}(L;\mathbb Z)\qquad(i\ge1).     \tag{3}
\]
For \(i=1\), this is the cokernel of \(\mathbb Z=H^0(U_\epsilon,\mathbb Z)\to H^0(L,\mathbb Z)\), which is zero because \(L\) is connected. In degree zero, a locally constant section supported at the nonisolated vertex is zero.

The stalk of the local-cohomology sheaf is the direct limit of these local support groups over neighborhoods of \(v\). Restrictions agree with the identity on link cohomology. Hence
\[
 \mathcal H^0_Y(\mathbb Z_X)_v=0,\qquad
 \mathcal H^i_Y(\mathbb Z_X)_v
 \cong\widetilde H^{i-1}(L;\mathbb Z)\quad(i\ge1).      \tag{4}
\]
Outside \(Y\), all these sheaves have zero stalk. Formula (4) therefore proves whole-sheaf vanishing. In particular,
\[
 \mathcal H^n_Y(\mathbb Z_X)_v
 \cong H^{n-1}(L;\mathbb Z)\qquad(n\ge3),              \tag{5}
\]
which verifies the asserted torsion-freeness clause and its index.

## 2. The finite counterexample

Put \(P=\mathbb{RP}^2\). Its standard cellular complex has one cell in dimensions \(0,1,2\), with \(d_2\) multiplication by \(2\) and \(d_1=0\). Thus its only nonzero reduced integral homology is
\[
 \widetilde H_1(P;\mathbb Z)=\mathbb Z/2.
\]
This known cellular calculation appears explicitly in Hatcher (2002, Example 2.42).

Let \(L=\Sigma P\), the unreduced suspension. Cover it by the two open thickened cones, each contractible, whose intersection deformation retracts onto the connected space \(P\). Van Kampen gives \(\pi_1(L)=0\). Reduced Mayer–Vietoris gives
\[
 \widetilde H_j(L;\mathbb Z)=
 \begin{cases}\mathbb Z/2,&j=2,\\0,&j\ne2.\end{cases}  \tag{6}
\]
The universal coefficient theorem then gives
\[
 \widetilde H^j(L;\mathbb Z)=
 \begin{cases}\mathbb Z/2,&j=3,\\0,&j\ne3.\end{cases}  \tag{7}
\]
In particular, \(H^2(L;\mathbb Z)=\operatorname{Hom}(\mathbb Z/2,\mathbb Z)=0\), while \(H^3(L;\mathbb Z)=\operatorname{Ext}^1(\mathbb Z/2,\mathbb Z)=\mathbb Z/2\). Hurewicz in degree two gives
\[
 \pi_2(L)\cong H_2(L;\mathbb Z)=\mathbb Z/2.           \tag{8}
\]

The real projective plane has a finite triangulation; suspension and cone preserve finite polyhedrality. Thus \(X=c(\Sigma\mathbb{RP}^2)\) is a finite polyhedron with \(v\) a subpolyhedron. Equations (1) and (4) give
\[
 \mathcal H^i_Y(\mathbb Z_X)=0\ (i<4),\qquad
 \mathcal H^4_Y(\mathbb Z_X)_v=\mathbb Z/2,
\]
\[
 \pi_2^Y(X,v)=0,\qquad\pi_3^Y(X,v)=\mathbb Z/2.
\]
Its local integral cohomological depth is exactly \(4\), and its homotopical depth is exactly \(3\). The mathematical counterexample in the packet is correct.

## 3. Detection of the last possible homology group

For any space \(L\), integral cohomology has the universal coefficient sequence
\[
 0\longrightarrow\operatorname{Ext}^1_{\mathbb Z}
       (H_{j-1}(L;\mathbb Z),\mathbb Z)
 \longrightarrow H^j(L;\mathbb Z)
 \longrightarrow\operatorname{Hom}_{\mathbb Z}
       (H_j(L;\mathbb Z),\mathbb Z)\longrightarrow0.   \tag{9}
\]
For a finitely generated abelian group \(A\), \(\operatorname{Hom}(A,\mathbb Z)=0\) precisely when \(A\) is finite torsion, and \(\operatorname{Ext}^1(A,\mathbb Z)\) is isomorphic, not canonically in general, to its torsion subgroup. These are Hatcher's Theorem 3.2 and Corollary 3.3. The cyclic-summand computation follows from the two-term free resolution of \(\mathbb Z/m\).

Set \(r=n-2\ge1\). If \(L\) is \(r\)-connected, Hurewicz gives \(H_j(L;\mathbb Z)=0\) for \(1\le j\le r\). Equation (9) and connectedness imply
\[
 \widetilde H^j(L;\mathbb Z)=0\quad(j\le r),\qquad
 H^{r+1}(L;\mathbb Z)
 \cong\operatorname{Hom}(H_{r+1}(L;\mathbb Z),\mathbb Z).
\]
The last group is torsion-free, without a finite-generation assumption on \(H_{r+1}\).

Conversely, suppose
\[
 \pi_1(L)=0,\qquad
 \widetilde H^j(L;\mathbb Z)=0\ (j\le r),\qquad
 H^{r+1}(L;\mathbb Z)\text{ is torsion-free}.          \tag{10}
\]
We already have \(H_1(L;\mathbb Z)=0\). All homology groups of the finite polyhedron \(L\) are finitely generated. For \(2\le j\le r\), equation (9) and \(H^j=0\) give \(\operatorname{Hom}(H_j,\mathbb Z)=0\), so \(H_j\) is finite torsion. For \(2\le j<r\), equation (9) in degree \(j+1\) embeds \(\operatorname{Ext}^1(H_j,\mathbb Z)\) into \(H^{j+1}=0\); hence \(H_j=0\). For the possible last group \(H_r\), it embeds \(\operatorname{Ext}^1(H_r,\mathbb Z)\) into the torsion-free group \(H^{r+1}\). This Ext group is finite torsion and is therefore zero, so \(H_r=0\).

Starting from simple connectedness, apply Hurewicz successively in degrees \(2,\ldots,r\). If all lower homotopy groups vanish, the first possible group \(\pi_j(L)\) equals \(H_j(L;\mathbb Z)=0\). Thus \(L\) is \(r\)-connected. Equations (2) and (5) prove the entire claimed equivalence for every \(n\ge3\). No splitting of the universal coefficient sequence is chosen or needed.

## 4. Boundary cases

For \(n=3\), \(r=1\). Homotopical depth at least \(3\) means exactly simple connectedness of \(L\). It already implies \(H^1(L;\mathbb Z)=0\) and
\[
 H^2(L;\mathbb Z)\cong\operatorname{Hom}(H_2(L;\mathbb Z),\mathbb Z),
\]
which is torsion-free. Thus the cohomology conditions are automatic in this case. The induction range \(2\le j\le r\) is empty, as required.

Let \(d=\dim L\). If \(n\ge d+2\), either side yields a simply connected, acyclic finite CW complex: no homology exists above degree \(d\). Hurewicz induction kills every homotopy group, and Whitehead's theorem implies that \(L\) is contractible. Conversely a contractible link satisfies all the conditions for every \(n\). The bound is precise: for \(d\ge2\), \(L=S^d\) satisfies the depth condition at \(n=d+1\) without being contractible. A connected zero-dimensional finite polyhedron is a point, and a simply connected finite graph is a tree, so neither low dimension is an exception.

## 5. Why finiteness matters

Compactness gives a cofinal family of uniform truncated cones. Finite generation of homology through degree \(r\) gives the algebraic converse in Section 3. The latter argument remains valid whenever these particular homology groups are finitely generated; it does not require finite generation of \(H_{r+1}\).

The finite-generation hypothesis cannot be silently deleted. Form the mapping telescope
\[
 T=\operatorname{Tel}
 (S^2\xrightarrow{\,2\,}S^2\xrightarrow{\,3\,}S^2
       \xrightarrow{\,4\,}\cdots),
\]
with the indicated maps of positive degree. This is a CW complex with a continuous height function to \([0,\infty)\). Every finite initial telescope retracts onto its final sphere. The image of a loop, or any finite singular chain, has bounded height. Consequently \(T\) is simply connected and
\[
 \widetilde H_j(T;\mathbb Z)=
 \begin{cases}
  \varinjlim(\mathbb Z\xrightarrow{2}\mathbb Z
             \xrightarrow{3}\mathbb Z\to\cdots)=\mathbb Q,&j=2,\\
  0,&j\ne2.
 \end{cases}
\]
The direct limit is \(\mathbb Q\): its denominators divide factorials, and every positive integer divides some factorial. Hurewicz gives \(\pi_2(T)=\mathbb Q\ne0\).

But \(\operatorname{Hom}(\mathbb Q,\mathbb Z)=0\), so
\[
 \widetilde H^j(T;\mathbb Z)=0\quad(j<3),\qquad
 H^3(T;\mathbb Z)=\operatorname{Ext}^1(\mathbb Q,\mathbb Z).
\]
The latter group is torsion-free. Multiplication by any positive integer \(m\) is an automorphism of \(\mathbb Q\). Its induced contravariant map on Ext is multiplication by \(m\), by additivity, and is therefore an automorphism. In particular, Ext has no nonzero element killed by \(m\).

Thus the right side of the link criterion at \(n=4\) holds for \(T\), while \(T\) is not \(2\)-connected. This isolates the finite-generation issue. It is not asserted here that the ordinary cone on this noncompact telescope has the same cofinal uniform neighborhood system; that broader sheaf assertion would require a separate neighborhood argument.

## 6. A direct consequence, without a novelty claim

The same calculation supplies a finite example for every \(n\ge4\). Take
\[
 L_n=\Sigma^{n-3}\mathbb{RP}^2,\qquad X_n=cL_n.
\]
The only nonzero reduced homology group of \(L_n\) is \(\widetilde H_{n-2}(L_n;\mathbb Z)=\mathbb Z/2\). The space is simply connected, and repeated Hurewicz identifies its first nonzero homotopy group in degree \(n-2\), also \(\mathbb Z/2\). Its first nonzero reduced integral cohomology is in degree \(n-1\). Therefore \(X_n\) has local integral cohomological depth exactly \(n\) and homotopical depth exactly \(n-1\). This is a deduction of the independent calculation, not a historical or novelty assertion.

## 7. Source-opening log and credit boundary

| Source | Passage actually opened | Use and limitation |
|---|---|---|
| Hatcher (2002), author-hosted Chapter 2 | Example 2.42, complete cellular calculation and conclusion | Known homology of real projective space. Suspension is computed above by Mayer–Vietoris. |
| Hatcher (2002), author-hosted Chapter 3 | Theorem 3.2 statement; following Ext calculations and Corollary 3.3; singular-cohomology application on p. 198 | Exact UCT and finite-generation algebra. No fresh full reading of the algebraic construction preceding Theorem 3.2 is claimed. |
| Hatcher (2002), author-hosted Chapter 4 | Theorem 4.32, whole statement and proof, pp. 366–367; Corollary 4.33 statement | Known absolute Hurewicz theorem. The independent work is its application and the converse torsion argument. |
| Mustaţă (n.d.), author-hosted note | Theorem 0.1, Proposition 0.4, and the entire four-page proof | Natural constant-sheaf/singular comparison on the neighborhoods used here. Read through the web source after direct download returned HTTP 403; no local PDF copy is claimed. |
| Sella (2016), arXiv metadata and abstract | Metadata and abstract only | A broader comparison exists; this is not used as a fully opened proof dependency. |

The Hatcher PDFs are cached only in research_cache/ega_hurewicz_background/. Their SHA-256 values are:

- Chapter 2: 7d18d52c9ae10ec5275f967451f98352b3098a04f251423a67a11b88724f464c.
- Chapter 3: 3fe35aae9c2bddc3720a86460e0d6bb6fd7dae3489f145f5475c3b4e71f6b793.
- Chapter 4: 2406a6d735efabec618e336e351066237f903b8c917a7ddc73034e80ba83b737.

No exact prior proof of the target finite-cone assertions was encountered in these background openings. The deliverable contains original deductions and bibliographical locators, not copied external source text. The historical conjecture and novelty claims retain their separate source-comparison gates.

## References

Hatcher, A. (2002). *Algebraic topology*. Cambridge University Press. Author-hosted chapters: https://pi.math.cornell.edu/~hatcher/AT/ATch2.pdf ; https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf ; https://pi.math.cornell.edu/~hatcher/AT/ATch4.pdf .

Mustaţă, M. (n.d.). *Singular cohomology as sheaf cohomology with constant coefficients* [Lecture note]. University of Michigan. https://websites.umich.edu/mmustata/SingSheafcoho.pdf .

Sella, Y. (2016). *Comparison of sheaf cohomology and singular cohomology* (arXiv:1602.06674v3) [Preprint]. https://doi.org/10.48550/arXiv.1602.06674 . Metadata only; not an additional proof dependency in this event.
