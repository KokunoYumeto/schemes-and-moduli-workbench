# Paper 22: complete post-freeze comparison

## 0. Verdict, scope, and immutable boundary

**Mathematical verdict: PASS for all three main theorems, for the empty-boundary amendment to the first two, and for the disconnected-source amendment to the third.** I found no mathematical gap requiring a change to a theorem or proof. The additional prescribed-discriminant correction in the manuscript also passes the algebraic checks below. Several arguments admit useful simplification, and one finite-type assertion in my frozen reconstruction deserves the explicit justification supplied in §4 of this comparison.

Reviewer identity: **GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime)**. This is a same-model independent statement-led reconstruction followed by an authorized comparison. It is not human review or formal verification.

The complete statement-only reconstruction was frozen before target access:

- File: `audit_work/records/p22_fresh_independent.md`.
- Freeze time: **2026-12-07 01:41:58.327591 UTC**.
- Length: **154193 bytes**.
- SHA256: **6da85d1099800594cf2927597c875adcf75a2750feb21fd215500cc53c2fc3f2**.
- Mode: **0444**.
- Separate manifest: `p22_fresh_independent.manifest.json`, 1862 bytes, SHA256 **2c360c4df8720497333953cfbb5e662c185ff65435fe3c39a20245252a1ca983**, mode 0444.

The root explicitly authorized comparison after reporting that it had read and accepted the complete frozen mathematical body. I recorded receipt using the actual clock at **2026-12-07 01:45:25 UTC**, in `p22_postfreeze_authorization.md`. The authorization covered only the named manuscript, the comparison, and the requested clarification; it did not authorize editing the manuscript. I have not edited it.

The initially authorized manuscript was `audit_work/drafts/22_picard_covers/paper.tex`, **94513 bytes**, SHA256 **c2bd3eacb7f1cbf8ef490423e92643f726cf3ac81d9ce455f5d59da483dff884**. An initial whole-file extraction was truncated. I therefore read the complete source in explicit chunks, covering lines 1–118, 119–224, 225–374, 375–523, 524–628, 629–774, and 775–end. The proof-by-proof assessment below concerns that complete text.

At 01:56 UTC the root added one qualitative-predecessor paragraph, its bibliography item, and corresponding method credit. The reported updated manuscript has **95513 bytes**, SHA256 **31eeb062b412a9909627df9ea9dd4ccb958ee780863db0df76587c6441987692**. I read the authorized delta receipt `p22_qualitative_credit_addendum.json` and the affected manuscript passages. The root's receipt states that no theorem or proof body changed. I also independently opened Kumar and Parameswaran's primary text and checked the cited definition and corollary; §7 gives the result. I did not read the root's underlying referee or source-read records.

During the final integrity check at **02:06:41 UTC**, the manuscript had become **95734 bytes**, SHA256 **a7b7c3a9b3fb85b2ae9847548e8b5a5d5ac0b2dd4ff49eab25ad2319b55100ed**. I read its updated method/verification paragraph: it now records the completed statement-only reconstruction, frozen-before-access boundary, full comparison, different determinant/extension presentation, Saïdi reliance, and initial-search metadata limitation. This factual update addresses the editorial action identified in §7.3. I made no manuscript change.

The root confirmed that the 31eeb→a7b7 delta was confined to that verification note. It then authorized one final typesetting/bibliography delta. I read the complete `audit_work/records/p22_visual_correction.diff`: four occurrences of `\mathcal\Delta` become `\Delta`, consistently denoting the same common discriminant, and the unchanged Pappas–Rapoport bibliography entry moves after Mondal. **This precise delta is approved.** The resulting target is **95702 bytes**, SHA256 **578f4d6284aca0ccfe9d06fb2153c3f64c2fc83f0b7249dea1722cadb1a62be9**, independently verified. These changes do not alter a mathematical assertion or argument. I did not inspect the root's PDF image or claim its visual check as my own.

Only the two authorized statement inputs, my own records, the delegated cover reconstruction, public literature, the expressly authorized target manuscript, and the expressly authorized delta receipt were exposed. No target test programs were read or run. The frozen reconstruction was not modified.

The pre-freeze provenance limitation remains: the first search response was not cached before an earlier context compaction; retained reference identifiers are listed in the frozen inventory, but not every original URL/query datum was recovered. There is also a separate post-freeze tool-cache limitation described precisely in §8. Neither limitation is concealed by calling this a complete source-metadata audit.

## 1. What the independent reconstruction establishes

Write

\[
W=1+g+|P|+\sum_{x\in P}d_x.
\]

The frozen reconstruction proves an upper bound of the required form \(q^{C_pWr^2}\) for linear and projective local-type fibres and for projective-semilinear fibres with fixed field character, including field-character image order divisible by \(p\). One deliberately loose common choice is

\[
C_p=100(p+1)^2\log_p(p+4).
\]

The cover theorem is proved with the stated exact upper bound \((n!)^{2h}n^{2D}\), allowing disconnected smooth projective sources. The statements permit empty fibres, arbitrary algebraically closed ground fields, and prescribed local types that need not descend to a finite field. Nothing in either proof replaces a complete local type by a conductor or different bound alone.

The reconstruction shares unavoidable structural ingredients with the target: invariant integral lattices, Frobenius contraction, a finite-dimensional algebraic parameter count, and local lifting followed by characteristic-zero permutation counting. Its quantitative representation presentation and its proof of constancy are materially different. It uses determinant tuples and extensions by a fixed rank-\(r-1\) subbundle, then a four-block Čech calculation; it does not use the target's length-seven/length-three partial resolutions and transferred Hom complexes. It proves constancy by normalization, purity, proper Künneth, and traits; it does not rely on the target's openness argument. These differences provide a useful cross-check of the two technically most substantial portions of the target.

For the cover theorem, the delegated independent derivation explicitly imports Saïdi's non-Galois local–global lifting theorem, Proposition 1.6 (Saïdi, 2004). That nearest-proof reliance was disclosed before freeze. The target instead supplies a finite-algebra patching argument with common-discriminant compatibility. The comparison below checks that additional argument directly. Neither the independent proof nor this comparison claims a new proof of Saïdi's theorem.

## 2. Invariant lattices, exact jets, and the quantitative family

### 2.1. The different and one-step Frobenius

**Target `lemma-p11-lattice`: PASS.** If the local different is \(s^\delta B\), the trace-dual calculation gives the inclusion with \(s^\delta\), even though this element need not be invariant. The crucial identity has the factor inside the Galois action:

\[
d w=\sum_i b_i\sum_{g\in G}g(d b_i^*w).
\]

Here \(b_i,b_i^*\) are trace-dual bases, and the identity \(\sum_i b_i g(b_i^*)=0\) for \(g\ne1\) cancels the other summands. One must not move \(d\) outside the inner action. The target does not make that error. Since \(d b_i^*\) is integral, each inner sum lies in the invariant lattice. This proof neither divides by \(|G|\) nor assumes tame ramification.

The invariant module is torsion-free over a DVR and has the correct rank by Galois descent; the target's minimal linear-dependence argument supplies the needed field-level statement. Applying coordinatewise \(p\)-th powers and faithfully flat descent yields inverse Frobenius pole bound

\[
c=\lceil p\delta/e\rceil.
\]

This is slightly sharper than the convenient \(p\lceil\delta/e\rceil\) used in my reconstruction. Both give the required uniform dependence on the normalized different.

**Target `lemma-p11-slopes`: PASS.** The maps in the Frobenius cycle and the maps obtained by multiplying their inverses by the pole divisor give inequalities for maximal slopes. The cycle forces the upper bound zero. Applying the same argument to the dual cycle gives lower bound \(-\Delta/(p-1)\). This does not assume Frobenius semistability. The target uses only the elementary inequality obtained from the pullback of a maximal-slope subbundle and the fact that a nonzero map constrains slopes. In the twisted case, the closing deck pullback preserves degree and slopes, so the cyclic argument still works.

### 2.2. Exact comparison from finite jets

**Target `lemma-p11-jets` and `example-p11-threshold`: PASS over arbitrary coefficient rings, including nonreduced ones.** The map transporting a comparison matrix has valuation improvement

\[
j\longmapsto pj-c.
\]

With \(L=N+c\) and \((p-1)N>c\), a comparison modulo \(t^L\) gives a first correction of order at least \(N\); successive corrections tend to infinite order. The formal limit exists coefficientwise in the complete power-series ring. Uniqueness is at the retained precision \(N\), not necessarily at the original precision \(L\). Matrix Frobenius makes the valuation estimate valid over every characteristic-\(p\) coefficient ring; reducedness and a bound on coefficient nilpotence are unnecessary.

The strict inequality is necessary. For the lower-left entry with diagonal model \(\operatorname{diag}(t^c,1)\), the transformation is \(b\mapsto t^{-c}b^p\). At \(c=(p-1)N\), the nonzero term \(t^N\) is fixed, defeating uniqueness. The stated small nonreduced example also correctly distinguishes an exact comparison with a prescribed \(N\)-jet from preserving every coefficient of an initially supplied \(L\)-jet.

In the semilinear setting, the contraction is applied simultaneously to the local branches permuted by the deck action. The chosen precisions are constant along an orbit. This adds a permutation to the same valuation calculation and introduces no averaging by the order of the field character.

### 2.3. Fixed resolutions and the separation of Hom lengths

**Target `lemma-p11-resolution` and `remark-p11-equal`: PASS.** With

\[
h=2g+4+\left\lceil\frac{\Delta}{p-1}\right\rceil,
\]

twisting by a line bundle of degree \(h\) makes the relevant bundles globally generated with the required vanishing. A general choice of \(r+1\) sections generates a rank-\(r\) bundle everywhere on a curve: rank failure has expected codimension two. The kernel is a line. The subsequent fixed rank-two terms and alternating line kernels have the displayed degrees; the generating spaces used at each stage are sufficiently positive and have vanishing \(H^1\). Thus the presentation exists uniformly and lifts over Artinian coefficient algebras.

The scheme-theoretic exactness assertion deserves attention. The equations \(d^2=0\), together with the required unit one-minors in consecutive maps, force exact rank one locally; they do not merely assert a rank condition on reduced fibres. After using a unit entry to split one differential, the next unit entry kills the possible residual nilpotent block. The resulting complex splits into elementary contractible pairs and its two end bundles. This validates the use over nonreduced parameter rings.

The unequal lengths are essential and the target computes them correctly. In the derived category the source and target partial resolutions have the forms

\[
P_F\simeq F\oplus T_F[7],\qquad
P_G\simeq G\oplus T_G[3].
\]

The unwanted Hom terms occupy cohomological ranges \([-3,-2]\), \([7,8]\), and \([4,5]\). They therefore do not contaminate degrees 0, 1, or 2, which are the degrees used for maps, equations, and comparison witnesses. The splitting uses that vector-bundle Ext in degree at least two vanishes on the curve after arbitrary coefficient base change; the two-affine Čech cover supplies that vanishing. Equal lengths would leave \(\operatorname{Hom}(T_F,T_G)\) in degree zero. The target's warning against the equal-length shortcut is correct.

For composition, the inclusion from the short resolution into the long resolution has the stated orientation. Testing an alleged identity after precomposition with the surjection from the top term is sufficient because that top term generates the actual bundle. No unsupported claim about an end-term identity is needed.

### 2.4. Finite transferred Hom complexes and polynomial degree

**Target `lemma-p11-transfer`: PASS.** The contraction of each fixed two-affine Čech complex can be chosen over the ground field and tensored with any coefficient algebra. The perturbation raises the internal resolution degree, whereas the fixed contracting homotopy preserves it. Consequently the geometric series used in the perturbation formula terminates at a length bounded by the fixed resolution widths, independently of rank, Frobenius period, or jet length.

With the sign convention in the target, the formulas

\[
Q=\sum_{j\ge0}(\delta h)^j\delta,\qquad
D=\pi Qi,\qquad i'=i+hQi,\qquad \pi'=\pi+\pi Qh,
\]

together with the corresponding corrected homotopy, have the required chain-map identities. The identities involving \(Q-\delta\) and \(Qi\pi Q+Q\partial+\partial Q\) have consistent signs. Cup products transported through these maps provide actual composition equations, not only equality of abstract dimensions. Boundary variables encode homotopies and do not introduce an unbounded algebraic degree.

The coordinate count has the required quadratic rank order. The top-to-top terms have multiplicity \(O(r^2)\) and line-bundle degree \(O_p(h+\Delta)\). Mixed terms have multiplicity \(O(r)\) and degree \(O_p(rh+\Delta)\). Bottom-to-bottom terms have bounded multiplicity and the same latter degree scale. There are only boundedly many blocks. Riemann–Roch bounds therefore give \(O_p((1+g+\Delta)r^2)\) coordinates per phase, including differentials and witnesses. Terminating perturbation and a single \(p\)-Frobenius step bound all equation degrees by a constant depending on \(p\), rather than on \(q\) or \(r\).

The jet framing equations also check: \(ud_1=0\), \(uv=1\), and \(vu-1=d_1w\) identify a free frame of the quotient bundle on the truncated disc. Restricting the first Čech degree-zero entry and sending Čech degree one to zero is a chain map for the chosen disc. Formal frames can be lifted from their truncated frames over the complete coefficient power-series ring. The framed top matrix of an arrow is formed with the correct source Frobenius. The number of jet and witness coordinates is \(O(r^2L)\), and convolution length does not increase polynomial degree.

**Target `proposition-p11-atlas`: PASS.** Encoding both the Frobenius map and its Cartier-multiplied inverse enforces the pole bound over the universal parameter ring, not only at closed points. The local jet equations impose the complete local model by the preceding contraction. One uses one \(p\)-step per phase; expanding a \(q\)-power equation would lose the required uniform degree bound, and the target does not do so. The fixed-vector construction produces finite étale local systems with the correct finite-field structure. The needed inverse Jacobian comes from invertibility of Frobenius on the open curve. Full faithfulness and the frame argument identify the intended representation classes. Coverage and parameter estimates agree with the theorem.

### 2.5. Openness and the component count

**Target `lemma-p11-open`: PASS.** Proper Hom representability applies to the actual bundles on the proper curve, because they are finitely presented and flat over the parameter base. Inverses and Frobenius compatibility are additional polynomial equations. An isomorphism over a nilpotent thickening on the open curve lifts uniquely through the equivalence of finite étale categories. The fixed complete local models and exact integral comparisons ensure that its local lift preserves the canonical invariant lattices. It therefore has no boundary poles and extends to the proper curve. Equality of the inverse and unit equations can be checked on the schematically dense open because the local parameters are non-zero-divisors on the bundle sheaves.

This establishes the infinitesimal lifting property for the represented Isom scheme. Finite presentation and the infinitesimal criterion give étaleness; checking at closed points suffices here because the schemes are of finite type over an algebraically closed field and the non-étale locus is closed. Images of these Isom schemes are open. Distinct represented classes have disjoint open images, so at most one class occurs on an irreducible component. This is stronger than merely having a pointwise finite automorphism group.

**Target `lemma-p11-bezout`: PASS.** For a component of dimension \(d\), choose \(m-d\) general linear combinations of the defining equations so that the component becomes a component of the resulting complete intersection at its generic point. Then intersect with \(d\) general affine hyperplanes, avoiding infinity and intersections with other components. Its contribution is a nonempty collection of isolated points. Ordinary isolated-intersection Bézout bounds these by \(D^m\). Summing over the \(m+1\) possible dimensions gives \((m+1)D^m\). The argument handles positive-dimensional components rather than applying a zero-dimensional estimate without justification. The prefactor is absorbed into the eventual \(q^{O_p(Wr^2)}\) bound.

The frozen reconstruction gives another component-count proof, using an active-component cutting argument and a determinant/extension atlas. It is not necessary to replace the valid target proof, but it removes much of the resolution machinery if a shorter exposition is desired.

## 3. Projectivization and the wild semilinear theorem

### 3.1. Twisted scalar cohomology and local refinements

**Target `lemma-p11-twistedh2`: PASS.** The scalar module must retain the actual field-character action. Its filtration by prime-power order gives rank-one \(\mathbf F_\ell\)-quotients. Such a character is trivialized by a cover whose group has order dividing \(\ell-1\), hence is invertible in \(\mathbf F_\ell\), even if that order is divisible by the geometric characteristic. Cartan–Leray and affine-curve cohomological dimension give the required \(H^2\)-vanishing. The passage from étale to continuous fundamental-group cohomology is justified through the covering tower and effacement of degree-one torsors. No trivial-action substitution occurs.

**Target `lemma-p11-localh1`: PASS, with a sharper result than my bound.** If the local field-character image has order \(a\) and \(q_0=p^{f/a}\), the exact local scalar group has size \(q_0-1\), in particular at most \(q-1\). On \(\mathbf Z/(q-1)\), the two cyclic operators are multiplication by \(q_0-1\) and by \((q-1)/(q_0-1)\). Their kernel/image sizes give \(H^1(C_a,M)=H^2(C_a,M)=0\), without assuming \(p\nmid a\). Inflation–restriction then reduces to Kummer classes over the field-character extension. Geometric deck action fixes valuation classes, while the coefficient action remains multiplication by \(q_0\). The invariant subgroup has the claimed order.

**Target `lemma-p11-scalardifferent`: PASS.** A scalar lift adds a tame extension of degree \(b\); the different tower formula changes the normalized different by \((b-1)/(eb)\le1\). Consequently same-field projective lifting, followed by at most \((q-1)^{|P|}\) choices of local scalar refinements, stays within the stated bound after changing its constant. The union-bound corollary for finitely many local choices is immediate and correct.

### 3.2. The exact skew Frobenius category

**Target `lemma-p11-skew`: PASS.** Let \(a=|\operatorname{im}\chi|\), \(\nu=f/a\), and \(q_0=p^\nu\). On the actual cyclic field-character cover, set \(T=\tau^*F_{q_0}^*\). A skew Frobenius map \(\Phi:T E\to E\) gives

\[
\Psi=\Phi\,T\Phi\cdots T^{a-1}\Phi:F_q^*E\longrightarrow E.
\]

The rotating-product identity supplies the semilinear deck transformation on the fixed vectors of \(\Psi\). Its \(a\)-fold iterate is \(\Psi\) on those fixed vectors, hence is the identity. This is the actual descent datum. It does not impose an unjustified relation saying that an arbitrarily chosen lift of a quotient generator in \(\pi_1(U)\) has order \(a\). The converse construction from a semilinear representation gives the same category, and isomorphisms are linear in the prescribed coefficient algebra. Thus the global count uses conjugation by the linear subgroup, as required.

A local restriction of the global cyclic torsor may be disconnected when the local field-character image is smaller than the global image. The same argument applies to that cyclic torsor with its branches and permutation action. The target's subsequent branchwise formulation already does this. A sentence explicitly saying that the local cyclic torsor need not be connected would help a reader, but no proof repair is needed.

### 3.3. Quantitative cancellation

**Proof of `theorem-p11-semilinear`: PASS.** If the local field-character ramification index is \(a_x\), and its different exponent is \(\delta'_x\), the tower formula gives restricted normalized different

\[
a_xd_x-\delta'_x
\]

before the harmless scalar-lift addition. The number of points above \(x\) is \(a/a_x\). Riemann–Hurwitz and these sums show that genus, number of boundary points, and the relevant pole-divisor degree on the cyclic cover are all \(O_p(aW)\). There are only \(\nu=f/a\) one-step phases. Multiplication cancels \(a\) and yields \(O_p(fWr^2)\) coordinates.

The closing term is the prescribed deck pullback of the initial bundle, not a new unrelated bundle. A divisor pulled back from the original curve supplies the required deck-compatible positive twist. Čech covers may likewise be pulled back. A chosen linear splitting of the Čech complex need not itself be deck invariant: deck pullback is a fixed linear operation in the finite presentation, which suffices for the degree bound. The long composite is used to establish effectivity, never expanded into defining equations. Local full semilinear conjugacy has at most \(f\) linear-conjugacy refinements per point, and the extra factor is absorbed. No part of this count uses tameness of the field-character cover.

### 3.4. Empty boundary and rank one

The manuscript's artificial-puncture reduction is valid for both representation theorems. Restriction along \(\pi_1(X\setminus\{z\})\twoheadrightarrow\pi_1(X)\) is injective on the relevant conjugacy classes, and trivial local type is prescribed at \(z\). The weight changes from \(1+g\) to \(2+g\le2(1+g)\). The same fixed field character restricts correctly. My frozen proof alternatively uses the \(2g\)-generator bound for the proper fundamental group.

In linear rank one, any nonempty fixed local-type fibre is a torsor under unramified characters and has \((q-1)^{2g}\) elements. In projective rank one with a fixed field character there is only one possible global map. These cases agree with the stated bounds and are not lost in rank-at-least-two presentation arguments.

## 4. Explicit clarification of the frozen reconstruction's finite-type Isom assertion

The final paragraph of frozen §5.2 uses the following implication: two structured finite local systems defined over an algebraically closed field \(k\), if isomorphic after an algebraically closed extension \(\Omega/k\), are already isomorphic over \(k\). The phrase “their finite-type Isom scheme” should be understood through proper normalization as follows. This supplies the requested detail without changing the frozen text or invoking invariance of the wild affine fundamental group under extension of the ground field.

Let \(U\subset X\) be the given open curve, with \(X\) smooth, connected, and proper over \(k\). First consider linear representations. Take the finite constant group \(G=\operatorname{GL}_r(\mathbf F_q)\) and the associated right frame torsors \(T_1,T_2\to U\). For semilinear representations, take

\[
G=\Gamma L_r(\mathbf F_q),\quad H=\operatorname{GL}_r(\mathbf F_q),
\quad G/H=\Gamma_q.
\]

The fixed character \(\chi\) gives one fixed \(\Gamma_q\)-torsor \(T_\chi\to U\), possibly disconnected, and each \(T_i/H\) comes with its identification with \(T_\chi\). An isomorphism of \(G\)-torsors inducing the identity on this fixed quotient is exactly an isomorphism in the category whose conjugating group is \(H\). This quotient condition is necessary: omitting it would allow full semilinear conjugacy.

Normalize \(X\) in the finite product of generic fields of \(T_i\), obtaining \(f_i:C_i\to X\). Since curves of finite type over a field are excellent, this normalization is finite. Each connected component of \(C_i\) is a normal curve over the perfect field \(k\), hence smooth; it is proper because it is finite over \(X\). The finite map is flat: its algebra is torsion-free over every local DVR of \(X\). Thus

\[
A_i=(f_i)_*\mathcal O_{C_i}
\]

is a vector bundle of finite rank on \(X\). Normalization similarly extends \(T_\chi\) to a proper normal curve \(D\to X\). The finite group actions and the quotient maps \(C_i\to D\) extend uniquely by integrality. Disconnectedness presents no difficulty: use product algebras throughout.

After base change to \(\Omega\), the curves \(C_i\) remain smooth and normal. They are the normalizations of \(X_\Omega\) in the generic algebras of \((T_i)_\Omega\). Hence an isomorphism of these torsors on \(U_\Omega\) extends uniquely to an \(X_\Omega\)-isomorphism of the \((C_i)_\Omega\). Group equivariance and, in the semilinear case, compatibility with \(D_\Omega\), extend from the dense open as well.

We now construct a finite-type scheme for these proper structured isomorphisms explicitly. The vector spaces

\[
V_{21}=H^0\bigl(X,\mathcal Hom(A_2,A_1)\bigr),\qquad
V_{12}=H^0\bigl(X,\mathcal Hom(A_1,A_2)\bigr)
\]

are finite dimensional by properness. For every \(k\)-algebra \(R\), their tensor products with \(R\) are the corresponding Hom modules after base change. Indeed all \(k\)-algebras are flat over \(k\), and the finite affine Čech complex computing these global sections commutes with such tensor products. In the affine space \(V_{21}\times V_{12}\), write a pair of prospective algebra maps as \((h,g)\). Impose preservation of unit and multiplication and the equations

\[
gh=\operatorname{id}_{A_2},\qquad hg=\operatorname{id}_{A_1}.
\]

Each equation takes values in a finite-dimensional global Hom space and is polynomial of degree at most two in the coordinates. Impose also the finitely many linear equivariance equations for \(G\) and, when needed, the linear equations expressing equality of the two maps from the fixed algebra of \(D\). The resulting closed subscheme of a finite-dimensional affine space is a finite-type \(k\)-scheme representing the proper structured isomorphisms.

An \(\Omega\)-isomorphism gives a point of this scheme over \(\Omega\), so the scheme is nonempty. Every nonempty finite-type scheme over an algebraically closed field has a closed \(k\)-point. That point gives the required isomorphism over \(k\), with all prescribed coefficient and quotient structures. This proves precisely the descent-of-isomorphism implication used at the end of frozen §5.2. The same construction justifies the finite-collection descent used in frozen §10.5 for characteristic-zero cover counting.

The constancy proof itself uses more than this elementary implication. Its uniform formal gauges kill boundary ramification after pullback to one fixed splitting curve. Purity applies over the regular product with an excellent trait. Proper Künneth then makes the finite cover and its finite structure maps constant after finite étale base change of the trait. Normalized blow-ups connect any closed point of an irreducible parameter scheme to its generic point. Those hypotheses and steps are already explicit in the frozen reconstruction. The present clarification only makes the final return from an algebraically closed extension to the original \(k\) completely transparent.

## 5. The cover theorem and the common-discriminant construction

### 5.1. Characteristic-zero counting

**Target `lemma-p11-charzero`: PASS.** Over \(\mathbf C\), Riemann existence turns an arbitrary degree-\(n\) cover into a permutation representation of the punctured target group. No transitivity condition is imposed, so disconnected sources are counted automatically. At a branch point with inertia permutation \(\sigma\), its discriminant multiplicity is

\[
\operatorname{ind}(\sigma)=n-\#\{\text{cycles of }\sigma\}.
\]

A permutation of index \(d\) is a product of \(d\) transpositions. The number of choices is therefore at most \(n^{2d}\), and the \(2h\) handle generators contribute at most \((n!)^{2h}\). Ignoring the product relation and simultaneous conjugation can only increase the count. The resulting bound is exactly \((n!)^{2h}n^{2D}\). Repeated discriminant points and non-simple ramification are covered by the same index calculation.

For an arbitrary algebraically closed characteristic-zero field, descend any allegedly too-large finite collection of covers and their common discriminant to a finitely generated field, then embed that field in \(\mathbf C\). Proper finite-type Isom, as constructed in §4, preserves the needed distinctness after passing between algebraic closures. Full formal power series of prescribed local algebras need not be descended for this argument; only the finite collection of actual covers and the common discriminant divisor are needed.

### 5.2. Lifting each local algebra

**Target `lemma-p11-locallift`: PASS.** A chosen uniformizer generates the finite totally ramified local extension, giving an Eisenstein equation of degree \(e\). Lift its coefficients so that the non-leading terms retain the required divisibility by the target parameter and the constant term divided by that parameter remains a unit. The relation has the form

\[
s^e+tU(t,s)=0,\qquad U(0,0)\in R^\times.
\]

The formal implicit-function argument solves for \(t\) as \(s^e\) times a unit. Thus the source is \(R[[s]]\), and the target algebra is finite free of rank \(e\). Its discriminant reduces to a parameter power times a unit. The Weierstrass argument therefore makes the discriminant quotient finite free of the prescribed rank over \(R\). After inverting the target parameter, its reductions modulo every power of the uniformizer of \(R\) are étale. Products handle all local factors.

The independent reconstruction uses a direct alternative: lift the series \(t=s^e u(s)\), then prove freeness by successive division with the basis \(1,s,\ldots,s^{e-1}\). That avoids choosing an Eisenstein equation. It is an optional simplification, not a correction.

### 5.3. Finite-algebra patching and algebraization

**Target `lemma-p11-patching`: PASS.** At each nilpotent level, a local equation for a boundary section is still a non-zero-divisor on the smooth base curve. The pair consisting of its localization and completion is a Beauville–Laszlo gluing pair. The equivalence for finite projective modules is fully faithful and compatible with tensor products. Consequently multiplication, unit, associativity, and commutativity descend with the module. This is the needed finite-algebra statement, rather than a claim that arbitrary ring objects glue without checking their module hypotheses. The Stacks Project, Theorem 15.92.16 and Lemmas 15.92.18–19, provide the applicable module results.

A prescribed formal parameter need not itself extend as a global algebraic function on the chosen neighbourhood. One can use an algebraic equation for the section there; its completion differs from the prescribed parameter by a unit. Localization and completion therefore give the same punctured formal neighbourhood. The target's patching argument is valid with this interpretation. Mentioning it explicitly would be a useful small exposition improvement.

**Proof of `theorem-p11-covers`: PASS.** Lift the proper target curve and its marked sections over a complete mixed-characteristic DVR. On the complement, finite étale covers lift uniquely through each nilpotent thickening. The specified local lifts have the same étale boundary restrictions, and these identifications also lift uniquely. The patching lemma yields compatible finite locally free algebras on the entire lifted curve. Proper formal existence algebraizes them; the finite-cover form used in the target has exactly the required proper special fibre hypothesis (Stacks Project, Lemma 30.28.2).

The resulting source is locally free over the target and smooth over the DVR. These properties hold around the special fibre from the fixed completed models and the lifted étale complement. A nonempty failure locus elsewhere would be closed in a proper scheme over the local base and would meet the special fibre, a contradiction. This properness argument is also what prevents an unnoticed generic-only defect.

The local discriminants are chosen once for the fixed local algebras. Their finite-flatness over the DVR makes the global discriminant a relative effective divisor of degree \(D\). At every nilpotent level, the local discriminant ideals and the unit ideal on the complement glue to the same ideal for every lifted cover; formal existence then identifies the global ideals. This justifies a common generic discriminant, not merely a common degree. The common-support assertion is necessary for the permutation count and is supplied.

There is a shorter alternative to the final ideal comparison. Once two global coherent ideals agree on the complement and at every completed boundary neighbourhood of the special fibre, the coherent quotient measuring their difference is supported on a closed set disjoint from the special fibre. Properness makes that support empty. This is the version used in frozen §10.3.

Finally, distinct special covers remain distinct over an algebraic closure of the generic field. A generic isomorphism is defined over some finite field extension. After integral base change, the smooth normal proper models are the normalizations of the target in their product generic algebras. The generic isomorphism therefore extends uniquely and reduces to a special-fibre isomorphism. This remains valid for disconnected sources. Applying the characteristic-zero count proves the exact stated bound.

### 5.4. Boundary cases

Degree one gives precisely the identity cover when the local data allow it. For empty boundary the count becomes \((n!)^{2h}\). If also \(h=0\), every connected étale cover has degree one, so there is exactly one degree-\(n\) cover with disconnected sources allowed: the disjoint union of \(n\) identity copies. The proof does not silently assume connectedness. For \(D\le cn\), the inequality \(n!\le n^n\) gives the advertised \(n^{O_{h,c}(n)}\) estimate. No additional genus or linear-series hypothesis on the source is used.

## 6. The prescribed-discriminant correction and the examples

The discriminant proposition was not in the isolated statement input. Its assessment is therefore explicitly **post-freeze**, not part of the independent theorem reconstruction.

### 6.1. The characteristic-two tame cubic obstruction

**Target `proposition-p11-discriminant-correction`: PASS for the stated cubic obstruction and criterion.** Consider the local special cover \(t=s^3\) in characteristic two. In any finite-flat lift over a complete mixed-characteristic DVR, a lifted source parameter identifies the smooth source with \(R[[s]]\). Successive source-coordinate changes eliminate terms of degree at least two in the deviation from \(s^3\); the coefficient 3 is a unit. The changes converge in the maximal-ideal topology and reduce to the identity on the special fibre. Thus the lift has normal form

\[
t=s^3+a_1s+a_0,\qquad a_0,a_1\in\mathfrak m_R.
\]

The trace discriminant is \(-4a_1^3-27(a_0-t)^2\). After multiplying by a unit its monic distinguished generator is

\[
(t-a_0)^2+\frac{4a_1^3}{27}.
\]

Prescribing \(t^2+2t\) forces \(a_0=-1\), contrary to reduction to \(s^3\). This remains impossible after every finite extension of the coefficient DVR. In characteristic two, the coefficient map reduces to \(b_1=0\), \(b_0=a_0^2\); its zero fibre has positive dimension. Thus the relevant discriminant map is not finite in this example. This is a local obstruction to the arbitrary-discriminant fitting step, not a refutation of the separate global proposition attributed to de Jong and Katz.

For a prescribed \(t^2+b_1t+b_0\) with \(b_0,b_1\in2W(k)\), coefficient comparison yields

\[
a_0=-b_1/2,\qquad
a_1^3=\frac{27}{4}\left(b_0-\frac{b_1^2}{4}\right).
\]

The first parameter lies in the maximal ideal precisely when \(b_1\in4W(k)\). After a finite extension, the second parameter has a root in the maximal ideal precisely when \(b_0-b_1^2/4\in8W(k)\), including the zero case. Necessity and sufficiency follow directly from the valuation of these expressions. The sharp divisibility criterion in the target is therefore correct.

### 6.2. The sufficient repair when every tame degree is less than p

The general repair also checks. In degree \(e<p\), use the normalized polynomial

\[
s^e+a_{e-2}s^{e-2}+\cdots+a_0.
\]

If the special discriminant is \(t^{e-1}\), all finite critical values are zero. Since every ramification index is at most \(e<p\), all local ramification is tame. The discriminant index over zero is \(e\) minus the number of distinct roots of the polynomial. Equality to \(e-1\) forces one root, hence a polynomial \((s-c)^e\). The missing coefficient of \(s^{e-1}\) and invertibility of \(e\) force \(c=0\). Thus the zero fibre of the discriminant coefficient map is zero dimensional.

The complete local parameter map is finite by complete Nakayama. Its source and target are regular power-series rings of equal dimension. The base uniformizer together with the target coefficient parameters form a system of parameters in the source; regularity makes it a regular sequence. The finite map is consequently flat. For several tame factors, after a finite DVR extension a prescribed distinguished discriminant polynomial splits into roots of positive valuation. Partition the roots into factors of the required degrees and use the finite flat parameter maps for the individual local factors. A generic point of each resulting finite flat base change gives, after normalization in a finite extension, parameters reducing to zero. Products produce the desired local lift. This proves the sufficient repair under the target's stated \(e_i<p\) hypothesis; it does not assert an unrestricted repair in small characteristic.

The algebraic calculation above was checked directly. I have not independently reopened the de Jong–Katz DVI in this post-freeze comparison, so I distinguish the verified obstruction and repair from a fresh page-by-page audit of that source's exact historical wording. The root's source-credit work is not silently counted as my own reading.

### 6.3. Remaining examples and scope

**Target `example-p11-as`: PASS.** For \(y^p-y=ax\), the local equation at infinity is \(t=as^p/(1-s^{p-1})\), and the derivative has valuation \(2p-2\). A nonzero multiple of \(t^{-1}\) cannot be an Artin–Schreier coboundary because such a coboundary with a pole has pole order divisible by \(p\). Equal kernels differ by an \(\mathbf F_p^\times\)-multiple. Thus infinitely many classes remain even with bounded normalized different, including after the indicated projective embedding. This validates the distinction between fixed complete local types and bounded numerical ramification.

**Target `example-p11-rankone`: PASS**, as discussed in §§3.4 and 5.4.

**Target `example-p11-wildfield`: PASS.** For \(p=2,f=6,a=2\), the scalar module has order 63, the coefficient action is multiplication by 8, and the two cyclic operators are multiplication by 7 and 9. Their images and kernels give the stated zero cohomology and local group of order 7. The nonreduced contraction evolves as \(\epsilon^{2^j}t^{2^j+1}\). The number of iterations needed to kill the coefficient can depend on its nilpotence order, while the strict jet threshold remains fixed. No claim of a uniform nilpotence-iteration bound is made.

## 7. Literature credit, possible simplifications, and editorial action

### 7.1. The newly added qualitative predecessor

The Kumar–Parameswaran paragraph is accurate. Definition 2.6(3) makes a finite cover essentially étale for branch data when its completed fields are contained in the prescribed local fields. Corollary 2.39 states finite rank of the resulting profinite fundamental group (Kumar & Parameswaran, 2015/2019). A representation with the fixed local splitting fields factors through that group, so a fixed finite target admits only finitely many such maps. This does not give the present uniform quadratic rank exponent. The distinction in the added paragraph is therefore justified, and the cited v1 numbering matches the primary PDF. I do not attribute an explicit rank-independent quantitative estimate to this predecessor.

The Harbater/Katz deduction displayed in the manuscript is algebraically correct: conjugate a finite \(p\)-group image into one fixed upper-unitriangular Sylow subgroup, bound actual local maps by ambient conjugation choices, and apply the stated local-to-global count. This gives the displayed exponent \(|P|r^2+\gamma r(r-1)/2\). In this comparison I checked that deduction, but did not reopen the full Katz text; the frozen exposure log distinguishes its earlier search snippets from full text. Likewise, I have not independently reread every paragraph of the Luo, Pappas–Rapoport, Crainic, Mondal, or de Jong–Katz sources in this post-freeze stage. The contraction, perturbation, and discriminant calculations needed here are checked directly above; the required general component bound also has the independently sourced Heintz route in the frozen proof. The stated historical credits should not be misreported as fresh full-text readings by this agent.

### 7.2. Optional mathematical simplifications

None of the following is required to make the current proofs valid.

1. **Replace the partial-resolution presentation by the determinant/extension presentation.** After fixing the determinant tuple, every relevant rank-\(r\) bundle can be written as an extension of a sufficiently positive determinant-dependent line bundle by a fixed \(\mathcal O(-mQ)^{r-1}\). The four Čech blocks of a Frobenius map satisfy triangular equations. The vanishing of one upper Hom cohomology group and of the relevant lower Hom groups supplies fixed linear solutions. This gives \(O_p(Wr^2)\) parameters per phase and equation degree at most \(p+3\) with jets, as proved in frozen §4. It removes the seven/three truncation and homological perturbation apparatus. The tradeoff is that determinant tuples and their twisted isogeny count must be explained explicitly.

2. **Use purity and proper Künneth for component constancy.** Frozen §5 supplies an alternative to the proper Isom étaleness proof. It makes the dependence on exact uniform local gauges particularly transparent, but imports purity and proper Künneth. The target's infinitesimal proof is already valid and may be preferable when minimizing those imports.

3. **Lift the local parameter series directly.** The proof in frozen §10.1 starts with \(t=s^e u(s)\), lifts its coefficients, and proves freeness by division. This reduces auxiliary choices in the local lifting lemma.

4. **Compare common discriminant ideals by proper support.** The coherent-quotient argument in §5.3 above can shorten the last step after formal patching. It still requires the fixed local discriminants and their flatness; it does not replace them by a mere equality of degrees.

5. **Mention disconnected local cyclic torsors and formal/algebraic parameters.** The two short clarifications in §§3.2 and 5.3 prevent readers from imposing hypotheses the arguments do not need.

### 7.3. The verification note was updated during this comparison

The 95513-byte manuscript said that the fresh reconstruction of the first two theorems and its comparison remained in progress. That statement became stale when this comparison was completed. While I was writing the report, the root updated the note. I read the new paragraph in the 95734-byte manuscript. It accurately records completion, freezing before target-proof access, the full comparison, the different determinant/extension method, Saïdi reliance, and the initial-search metadata limitation. The checks remain same-model AI checks, with no human review or proof-assistant verification. No further change to that paragraph is requested by this comparison.

I have not made this edit. I also do not certify the separate finite test programs named in the manuscript: I neither opened nor executed them in this task. All mathematical checks reported here were reasoning checks from the definitions, formulas, and cited theorem hypotheses. Filesystem hashes, document lengths, and the exposure-inventory parsing are metadata operations, not mathematical tests.

## 8. Exact post-freeze exposure and source-read record

### 8.1. Local and collaboration exposures

| Exposure | Scope and disposition |
|---|---|
| Root comparison authorization | Received after immutable freeze; actual clock receipt 01:45:25 UTC; root acceptance reported, not substituted for my own target read. |
| Initial authorized target | SHA256 c2bd3eacb7f1cbf8ef490423e92643f726cf3ac81d9ce455f5d59da483dff884; 94513 bytes; full source read in the seven explicit ranges in §0 after the first extraction was truncated. |
| New credit delta | Root explicitly authorized reading `p22_qualitative_credit_addendum.json`; read complete receipt, affected introduction and bibliography/method passages of the 95513-byte target. No underlying referee/source record opened. |
| Final verification-note delta | Read the method/verification and adjacent bibliography passages of the 95734-byte target after its new hash was observed at 02:06:41 UTC; the note accurately reflects completed work. |
| Final typesetting/bibliography delta | Root explicitly authorized `p22_visual_correction.diff`; read the complete diff, confirmed the four common-discriminant glyph corrections and one bibliography reordering, and verified the resulting 95702-byte manuscript hash. The root confirmed the preceding verification-note-only delta. |
| Own frozen reconstruction | Reopened the heading/Isom locators and full §5.2 to write the precise clarification; no modification. |
| Own authorization receipt | Read to confirm timestamp and authorized hash. |
| Target labels | Extracted all theorem/lemma/proposition/corollary/example/remark declarations to verify coverage of all 25 formal items. |
| Target test code | No access and no execution. |
| Other paper materials, target records, sibling/root proof notes | No access. |

The original statement input, amendment, delegated-cover exposure, and all pre-freeze primary searches and readings remain documented in the immutable reconstruction and its manifest. This report does not retrospectively reclassify the post-freeze discriminant work as an independent reconstruction.

### 8.2. First post-freeze primary opens, retained locators

These returns were read before the later runtime replacement. Their source identifiers, URLs, and read scope survived in the task summary:

| Reference identifier | Exact URL | Observed/read scope |
|---|---|---|
| `turn272793688view0` | https://stacks.math.columbia.edu/tag/08K6 | Full displayed page, lines 0–76; Proposition 99.3.10, affine and finitely presented Hom under the proper-support/flatness hypotheses. |
| `turn272793688view1` | https://stacks.math.columbia.edu/tag/0BP2 | Displayed lines 0–92 of 118; Theorem 15.92.16 and the module gluing equivalence; incidental comments were not used as mathematical authority. |
| `turn272793688view2` | https://stacks.math.columbia.edu/tag/0BNI | Displayed lines 0–54 of 268; initial gluing-pair definitions and finite-generation facts. Later targeted reads below cover the projectivity statements. |
| `turn272793688view3` | https://stacks.math.columbia.edu/tag/09ZT | Full displayed page, lines 0–70; Lemma 30.28.2, algebraization of compatible finite covers with proper special fibre. |

A subsequent call requested finds for “Lemma 15.92.18” and “Lemma 15.92.19” on `0BNI`, and opens of `0BQB`, `02HT`, `02HM`, and `00UR`. Its displayed result exceeded the available context and was truncated. Its full result had been placed in ephemeral tool storage, but the execution runtime was replaced before I could inspect it selectively. The exact reference identifiers and full displayed scope of that lost return were not retained. I therefore do **not** claim it as a complete read. I repeated those exact source requests and recorded the replacement results below. This post-freeze cache limitation is separate from the pre-freeze initial-search metadata limitation.

### 8.3. Repeated and targeted primary reads

The exact returned identifiers, URLs, source operations, and all displayed line intervals are preserved in:

- `p22_postfreeze_source_refetch.json` — seven source blocks; 3829 bytes when written.
- `p22_postfreeze_source_targeted.json` — six source blocks; 3334 bytes when written.

These records retain metadata and response hashes rather than reproducing long source excerpts. The requests and substantive read scope were:

| Request/identifier | Exact locator and scope |
|---|---|
| `turn124505794view0`, `turn235053106view0` | https://stacks.math.columbia.edu/tag/0BQB; initial abbreviated open, then targeted open at line 23; Lemma 58.8.3 and its thickening hypothesis read. |
| `turn124505794view1`, `turn235053106view1` | https://stacks.math.columbia.edu/tag/02HT; initial abbreviated open, then targeted open at line 25; Noetherian finite-type infinitesimal smoothness criterion, including the small-extension/residue-field form. |
| `turn124505794view2`, `turn235053106view2` | https://stacks.math.columbia.edu/tag/02HM; initial abbreviated open, then targeted open at line 23; locally finitely presented plus formally étale is equivalent to étale. |
| `turn124505794view3`, `turn235053106view3` | https://stacks.math.columbia.edu/tag/00UR; initial abbreviated open, then targeted open at line 24; finite-presentation ring version of the same criterion and displayed proof. |
| `turn124505794view5`, `turn124505794view6` | https://stacks.math.columbia.edu/tag/0BNI; exact finds “Lemma 15.92.18” and “Lemma 15.92.19”; returned gluing-pair context and the flatness/projectivity statements with their proof portions. All incidental displayed intervals are in the metadata file. |
| `turn124505794view4` | https://arxiv.org/pdf/1512.03235; initial PDF open returned header and abstract beginning; the header identifies version 1, 10 December 2015. |
| `turn235053106view4` | Same primary PDF; exact find “Definition 2.6.”; read definition 2.6(1)–(3), surrounding branch-data and essentially-étale context, and all additional displayed snippets. |
| `turn235053106view5` | Same primary PDF; exact find “Corollary 2.39.”; read the corollary and displayed proof, the neighbouring domination/quotient statements and Theorem 2.40, and all incidental displayed snippets. This was not a full sixteen-page read. |

All these accesses succeeded. The only post-freeze access limitation was output truncation followed by loss of the ephemeral cached return, now disclosed and remedied by targeted repeated reads. No search engine query or target-adjacent proof search was performed during this post-freeze source check.

### 8.4. Applicable imported results and primary references

The complete pre-freeze import table, exact hypotheses, nearest-proof reliance, and APA references are in frozen §§1 and 12 and its exposure appendices. For the new target-specific checks, the relevant imports are these:

- **The Stacks Project Authors (2026), Proposition 99.3.10, Tag 08K6:** the Hom functor for finitely presented sheaves in the stated flat proper-support situation is affine and finitely presented. Here the sheaves are bundles on the proper curve over the finite-type parameter scheme. https://stacks.math.columbia.edu/tag/08K6
- **The Stacks Project Authors (2026), Lemma 58.8.3, Tag 0BQB:** finite étale categories are equivalent across a thickening. This applies both to local-system isomorphisms and to the complement in the nilpotent-level lifting construction. https://stacks.math.columbia.edu/tag/0BQB
- **The Stacks Project Authors (2026), Lemmas 10.141.2, 37.8.10, and 10.150.3:** the displayed finite-type/finitely-presented infinitesimal criteria supply the openness proof's passage from lifting to étaleness. https://stacks.math.columbia.edu/tag/02HT ; https://stacks.math.columbia.edu/tag/02HM ; https://stacks.math.columbia.edu/tag/00UR
- **The Stacks Project Authors (2026), Theorem 15.92.16 and Lemmas 15.92.18–19:** the gluing-pair equivalence and detection of flatness and finite projectivity apply with a Cartier equation and its completion. Multiplication and unit descend by full faithfulness. https://stacks.math.columbia.edu/tag/0BP2 ; https://stacks.math.columbia.edu/tag/0BNI
- **The Stacks Project Authors (2026), Lemma 30.28.2, Tag 09ZT:** over a complete Noetherian base, compatible finite covers of the thickenings algebraize when the special cover is proper. The target is proper here, so the hypothesis holds. https://stacks.math.columbia.edu/tag/09ZT
- **Kumar, M., & Parameswaran, A. J. (2015/2019).** *Formal orbifolds and orbifold bundles in positive characteristic*. Version 1, arXiv:1512.03235, Definition 2.6(3) and Corollary 2.39. Published in *International Journal of Mathematics, 30*(12), 1950067. https://arxiv.org/pdf/1512.03235 ; https://doi.org/10.1142/S0129167X19500678

The original independent cover proof's principal import remains **Saïdi, M. (2004), Proposition 1.6**, *Wild ramification and a vanishing cycles formula*, *Journal of Algebra, 273*(1), 108–128, https://doi.org/10.1016/S0021-8693(03)00288-6. Its relevant author-PDF passages were read before freeze and are logged there. The target's explicit patching proof supplies an independently checked route through the compatibility needed for a common discriminant.

## 9. Completion and limits of the verdict

Every one of the target's 25 formal statements, and every proof contributing to the three main bounds, has been covered above. The additional discriminant proposition and all examples were checked after authorized target access. The two stronger amendments are proved, not merely consistent with the original statements. No weaker quantitative substitute is used for either representation theorem, and the cover estimate retains its exact stated form.

The mathematical comparison is complete. There is no outstanding mathematical gate. The optional simplifications do not downgrade the current proof, and the finite-type Isom clarification in §4 is a full justification of a compressed assertion in my frozen reconstruction. The root has already updated the verification paragraph. Remaining actions belong to its publication workflow: decide whether to adopt any optional exposition improvements, and perform its final build and visual checks. I have not edited the manuscript, run its tests, or claimed a bibliographic full-text read beyond the precisely recorded scope.
