# Paper IV: coefficient, descent, and primary-source audit

Date: 29 November 2026. Auditor: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed; agent `ega_audit`. These are targeted checks after reading the source arguments, not statement-only independent re-proofs and not novelty certificates.

## Scope and result

The source under review is `source/returns/RESEARCH_SA22_run2/RESEARCH_SA22/sections/part_B.tex`, principally lines 1244–1595, SHA-256 `72082288cab2f2f66236f681d42acc6dbce2467fc77f7812abbfa8d38fcb3493`. The later homotopy clauses of `B:subject15` and `B:subject21` were also compared, only within the scope specified below. No source statement beyond that scope is certified by this record.

All six principal source arguments pass the targeted mathematical check. Their roles differ: the henselized-cover and Čech-idempotent arguments supply concrete deductions; the nodal integer example and the henselian affine-line example have published predecessors requiring explicit credit; the punctured-completion assertion is an existing theorem. The homotopy extensions are existing theorems with a specific coefficient category. No manuscript text is drafted here.

| Source label | Exact checked scope | Classification and conclusion |
|---|---|---|
| `B:henselized-affine-cover` | Finite affine-henselization cover of a qcqs pair satisfying universal degree-zero comparison; fpqc and valuative covering properties; torsion cohomological descent | Valid deduction, using standard flatness and published descent. Does not imply that all Čech terms are henselian pairs. |
| `B:henselized-Cech-obstruction` | Explicit nonzero idempotent in the tensor square, its zero reduction, and failure of coverage after henselizing that tensor square | Valid concrete obstruction. The denominator is a unit because it comes from a henselian factor, not because its reduction is a unit in the tensor product. |
| `B:constant-integer-rigidity` | Completed nodal plane curve; vanishing on the normal ambient affine scheme and (H^1(Z,\mathbb Z)=\mathbb Z) | Valid. The counterexample mechanism is already AHHR Example 3.1, communicated by K. Česnavičius. The displayed normalization gives the explicit group calculation. |
| `B:H0-counterexample` | (\mathbb G_{m,\mathbb C}\), its point (1), and coefficients (\mu_n) | Valid standard Kummer example; comparison for this one sheaf in degree zero does not impose universal degree-zero comparison. |
| `B:nontorsion-rigidity` | Étale inverse image of the additive structure sheaf on a henselian affine line; nonzero closed-fibre degree-one cohomology | Valid after the explicitly checked change-of-site bridge below. The nonvanishing class is GKU Theorem 3.2. |
| `B:Fujiwara` | Torsion étale cohomology on the punctured spectrum of a henselian pair with finitely generated ideal, before and after completion | Exactly the modern Fujiwara–Gabber theorem, BM Theorem 6.11. Cite it; no new re-proof is needed. |

## 1. Henselized affine covers and the descent obstruction

### 1.1 The cover

Let (X) be qcqs, (Z\hookrightarrow X) closed, and assume that restriction to (Z) is bijective on sections of every étale sheaf of sets on (X). Every nonempty closed subset (T\subset X) meets (Z): otherwise the sheaf represented by the open (X\setminus T) would have a section on (Z) and none on (X). Consequently, every point of (X) specializes to a point of (Z), by applying this observation to its closure.

Choose finitely many affine opens (U_a=\operatorname{Spec}A_a) whose union contains (Z). Their union is all of (X), since an open containing a specialization contains its generizations. Write (I_a) for the ideal of (Z\cap U_a), and (W_a=\operatorname{Spec}(A_a)^h_{I_a}). The map (A_a\to (A_a)^h_{I_a}) is flat, ind-étale, and an isomorphism modulo (I_a) (Stacks Project, Tag 0AGU; full unit read). A point of (Z\cap U_a) therefore lifts to (W_a), and generalizations lift under flat maps (Tag 03HV). It follows that (W=\coprod_aW_a\to X) is surjective. Quasi-separatedness of (X) makes each affine-to-(X) map quasi-compact; thus the finite union is an fpqc cover.

The source's valuative argument is also sufficient. After base change to a valuation ring (V), select a point over its closed point and a generization over the generic point. The local ring of the reduced closure of that generization is a local domain containing (V). A valuation ring dominating this local domain exists by Tag 00IA. Its map from (V) is local and injective, hence faithfully flat, and supplies the required lift. No finite-presentation assumption is being silently added to the henselization map.

For torsion abelian étale coefficients, Bhatt and Mathew (2021, Proposition 5.2) provide (v)-descent; their Theorem 5.4 supplies the stronger arc-descent statement. Their formal statement fixes coefficients on an affine base. Applying it on affine opens with the restricted coefficient sheaf, and then ordinary étale descent, gives the claimed relative application. This does not justify replacing individual Čech terms by their henselizations.

### 1.2 The tensor-square idempotent

Set (A=k[[x,t]]), with (operatorname{char}k=0), and (B=(A[1/x])^h_{(t)}). Its reduction modulo (t) is (k((x))); it is the ordinary henselization of the discrete valuation ring (A_{(t)}). Let (u\in tB) solve (u^2-u=t/x), and put (C=B\otimes_A B), (u_1=u\otimes1), (u_2=1\otimes u). With (delta=u_1-u_2) and (d=2u_1-1), direct subtraction gives (delta^2=ddelta). The element (d) is a unit because (2u-1) is a unit of (B). Hence (e=delta/d) is an idempotent and (e\bmod t=0).

The discriminant ((x+4t)/x) is not a square in (operatorname{Frac}(A)): its valuation at the height-one prime ((x+4t)) is odd. The two conjugate embeddings of the quadratic subfield extend to embeddings of (operatorname{Frac}(B)) in an algebraic closure. They give a map (C\to\overline{\operatorname{Frac}(A)}) taking (e) to (1), so (e\ne0). Multiplication (C\to B) takes (e) to (0), so (e\ne1). Thus a nonempty open-and-closed component misses (V(t)). Its characteristic function witnesses noninjectivity of degree-zero restriction for a two-element constant sheaf.

Henselizing ((C,tC)) kills (e), since a henselian pair has the same idempotents as its reduction. A field point on the missing component cannot lift after any field extension. Therefore this replacement is neither a (v)-cover nor an arc-cover. This proves the precise failure of the proposed term-by-term Čech repair. It does not assert a failure of the cohomological descent theorem itself.

## 2. The coefficient examples

### 2.1 Constant integers on the completed nodal curve

The source takes (f=y^2-x^2(x+1)), the (f)-adic completion (A) of (mathbb C[x,y]), (X=\operatorname{Spec}A), and (Z=V(f)). Completion is regular over a G-ring (Tag 0AH2), and flat local ascent of regularity with regular fibre (Tag 031E) makes (A) regular. It is Noetherian and the pair is henselian (Tag 0ALJ). The nodal curve is integral. Its connectedness and henselian idempotent lifting make (A) connected; a connected regular Noetherian scheme is integral and normal.

The asserted vanishing (H^1(X_{\mathrm{ét}},\mathbb Z)=0) is consistent with the source's generic-point proof: a continuous homomorphism from a profinite Galois group to the discrete group (mathbb Z) has finite, hence zero, image; the resulting generic section of a torsor extends across normal étale trivialization charts, where the integer is constant on every connected component. This is the same normality mechanism used in the published nodal counterexample.

For the exact closed-fibre group, normalize by (t\mapsto(t^2-1,t(t^2-1))). The normalization is (mathbb A^1), with the two points (t=1,-1) over the node. The constant-sheaf sequence has diagonal map at this two-point fibre and difference as cokernel. Finite pushforward is exact for all abelian étale sheaves by **Tag 03QP**, not Tag 03QQ. The global difference map on constant integers is zero, while (H^1(\mathbb A^1_{\mathbb C},\mathbb Z)=0), giving (H^1(Z,\mathbb Z)\cong\mathbb Z).

Alper, Hall, Halpern-Leistner, and Rydh (2024, Example 3.1) already use a nodal cubic in (mathbb A^2_{\mathbb C}), its completion, and a nontrivial infinite cyclic torsor that cannot extend to the normal completion. Their example explicitly credits K. Česnavičius and refers to SGA 3, II, Exposé X, §1.6 for the infinite-chain torsor. The present polynomial and normalization are an explicit specialization and calculation, not a new discovery of failure with constant integer coefficients.

### 2.2 One-sheaf degree-zero comparison

For (X=\mathbb G_{m,\mathbb C}), (Z=\{1\}), and (n>1), both groups of sections of (\mu_n) are the (n)-th roots of unity. The Kummer sequence and (operatorname{Pic}(mathbb G_m)=0) give (H^1(X,\mu_n)\cong\mathbb Z/n\mathbb Z), whereas the point has zero first cohomology. The cover (s^n=t) is the explicit nontrivial class. This elementary example checks the quantifier warning only; it has no claim to the universal ((H_0)) hypothesis.

### 2.3 The additive inverse-image example and its published input

Put (R=mathbb C[[t]]), (A=R[x]), (B=A^h_{(t)}), (X=\operatorname{Spec}B), and (Z=\operatorname{Spec}(B/tB)\cong\mathbb A^1_{\mathbb C}). Let (mathcal F=i^{-1}\mathcal O_X), regarded as an abelian étale sheaf. This sheaf is not being identified with (mathcal O_Z).

Gongyo, Kato, and Uchiba (2026, Definition 1.3 and Theorem 3.2) construct a nonzero degree-one class on the henselian affine line over a characteristic-zero henselian discrete valuation ring. For the present example, the two opens are (D(x)), (D(x-1)), and the class is represented by (1+2w), with (w^2+w=t/(x(x-1))) and (w\equiv0\pmod t). Their full proof of Theorem 3.2, including the auxiliary involution and Čech-injectivity lemmas, was opened and checked. It applies to this exact (R) and nonzero parameter (t). The paper should cite this theorem rather than reproduce its proof as a new one.

The additional bridge to the étale inverse-image example is as follows. For (g=x,x-1,x(x-1)), let (E_g=(A_g)^h_{(t)}\cong(B_g)^h_{(t)}); the equality follows from the universal property of henselization. The map (B\to E_g) is ind-étale. For such a map, the inverse image of the étale structure sheaf is the structure sheaf: at corresponding geometric points the strict localizations agree, by expressing the source as a filtered colimit of étale algebras. Restriction from (operatorname{Spec}E_g) to its closed fibre therefore identifies the pullback of (mathcal F) with the appropriate inverse image of (mathcal O_{E_g}). Degree-zero comparison for the henselian pair ((E_g,tE_g)) gives

\[
\Gamma(D(g)\subset Z,\mathcal F)=E_g.
\]

The Čech quotient for the two opens is thus exactly the quotient in GKU. Its injection into étale (H^1(Z,mathcal F)) sends the published nonzero class to a nonzero class. In contrast, (H^1(X,\mathcal O_X)=0), by quasi-coherent étale/Zariski comparison on an affine scheme (Tag 03P2). This supplies the required category-aware deduction; it does not silently replace étale inverse image by tensor-product pullback.

## 3. Precise existing comparison theorems sufficient for the paper

### 3.1 Punctured completion

Bhatt and Mathew (2021, Theorem 6.11) directly give the sufficient assertion: if ((A,I)) is henselian and (I) is finitely generated, then passage from (operatorname{Spec}A\setminus V(I)) to the corresponding open of the (I)-adic completion preserves all étale cohomology with any torsion abelian sheaf pulled back along that map. No Noetherian hypothesis or common torsion exponent is required. The full theorem and proof, its preceding Corollary 6.10, and the following historical remark were read.

Their historical remark distinguishes Fujiwara's Noetherian theorem from Gabber's extension. The exact modern result is enough for the paper. This audit does not claim to have opened the relevant passage in Fujiwara's original article. Its bibliographic DOI is `10.1215/S0012-7094-95-08002-8`.

### 3.2 Torsion spaces and profinite shapes

Haine, Holzschuh, and Wolf (2024, Definition 1.9) use a **truncated** étale sheaf of spaces that is a filtered colimit of constructible sheaves with finite homotopy types on their strata. The word “torsion” here must retain this definition; arbitrary unbounded sheaves with torsion homotopy groups have not been covered by this source comparison.

Their Corollary 2.34, with Notation 2.33, applies to a proper scheme over any henselian pair and its closed fibre. It preserves sections of every such torsion sheaf of spaces and identifies their profinite étale homotopy types. In particular it includes the affine pair by taking the proper identity morphism of (operatorname{Spec}A). Their Corollary 2.36 applies to a henselian pair with finitely generated ideal and any open (U\subset\operatorname{Spec}A) containing the complement of (V(I)); it compares (U) with its base change to the completion, with the same coefficient and profinite-shape conclusions. Both are on published p. 24 of 45. Corollary 2.22 is the reduction used in their proofs; its entire statement and proof were also read.

These are existing results. They do not by themselves establish a nonabelian extension of the new nonproper separated finite-type theorem in Paper IV. The source's `B:subject15` is checked here only in its henselian-comparison clause, not its schematization clause. The `B:subject21` check here covers only its affine/proper and punctured homotopy extensions, not its entire omnibus statement.

The published PDF and arXiv v2 both cite ILO **Exposé XX, Théorème 2.1.2** in the proof of Corollary 2.36. An earlier web extraction appeared to say XIX; direct reading of the downloaded published PDF resolves that apparent discrepancy. The earlier caution about a published/source mismatch is withdrawn.

## 4. Source-opening and version record

External source copies and diffs remain in `research_cache/ega_paper04_sources/`, outside deliverables.

| Primary source opened | Exact material actually read | Access/version result |
|---|---|---|
| Bhatt–Mathew, official arXiv source `1807.04725v4` | §5 Lemma 5.1, Proposition 5.2, Theorem 5.4; §6 Corollary 6.10, Theorem 6.11, following historical remark; complete proof units | Extracted from the parent's official source archive. Bibliographic publication: *Duke Mathematical Journal*, 170(9), 1899–1988 (2021). |
| GKU, official arXiv source `2609.30851v2` | Definition 1.3; henselian-scheme structure-sheaf convention; Lemmas 3.1, 3.3, 3.4 and Theorem 3.2 with full proof | Downloaded v2 source and diffed against supplied v1. Mathematical source unchanged; changes are confined to disclosure and acknowledgments. |
| HHW, official arXiv source `2304.00938v2` and author-hosted published PDF | Definition 1.9, Corollary 2.22, Notation 2.33, Corollaries 2.34 and 2.36, complete associated proofs | Published PDF confirms numbering and assumptions. Publication: *Journal of Topology*, 17(4), e70009 (2024). |
| AHHR, publisher HTML | Full Example 3.1 and its credit line | Directly matches the known nodal/integer mechanism. |
| Stacks Project, supplied complete TeX units | 0AGU, 03HV, 00IA, 0AH2, 031E, 0ALJ, 03QP, 03P2 | Full statements and proof units opened. Other previously audited Gabber and proper-base-change units are recorded in the independent comparison audit. |

The GKU v2 archive SHA-256 is `e27bb5ad5ed1da3183911c227a588a096cf3d8d30926353d476a539a8bdfe830`; its principal TeX file is `39210e115457737303ed882a5b54f3bb4b6c32485de3fc0bb279c16f2c3f4871`. The HHW v2 source archive SHA-256 is `459e9418b24fe3b5409238df31e2c4246b089cc52606ebf28e205e29fef70d67`; the published PDF is `5549246d4e397b1e233814dcb8a9d0aada1795f10bbf4ccd2cdeed6072f7d8af`.

## References

Alper, J., Hall, J., Halpern-Leistner, D., & Rydh, D. (2024). Artin algebraization for pairs with applications to the local structure of stacks and Ferrand pushouts. *Forum of Mathematics, Sigma, 12*, e20. https://doi.org/10.1017/fms.2023.60

Bhatt, B., & Mathew, A. (2021). The arc-topology. *Duke Mathematical Journal, 170*(9), 1899–1988. https://doi.org/10.1215/00127094-2020-0088

Fujiwara, K. (1995). Theory of tubular neighborhood in étale topology. *Duke Mathematical Journal, 80*(1), 15–57. https://doi.org/10.1215/S0012-7094-95-08002-8 [Bibliographic and historical reference; the original theorem passage was not opened in this audit.]

Gongyo, Y., Kato, F., & Uchiba, T. (2026). *Non-vanishing of the structure-sheaf cohomology of affine henselian schemes and henselian affinoids* (Version 2). arXiv. https://arxiv.org/abs/2609.30851v2

Haine, P. J., Holzschuh, T., & Wolf, S. (2024). Nonabelian basechange theorems and étale homotopy theory. *Journal of Topology, 17*(4), e70009. https://doi.org/10.1112/topo.70009 ; published author copy: https://peterjhaine.github.io/files/nonabelian_basechange_etale_homotopy-published.pdf

The Stacks Project Authors. (2026). *The Stacks Project*. Tags 0AGU, 03HV, 00IA, 0AH2, 031E, 0ALJ, 03QP, and 03P2. https://stacks.math.columbia.edu/
