# Paper 22: frozen statement-led reconstruction

## 0. Identity, scope, and exposure boundary

**Model identity:** GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime). This is a same-model independent reconstruction. It is not a human referee report, a formalization, or a proof checked by a proof assistant.

The only target-specific mathematical input was the complete statement-and-setup extract at /workspace/scratch/26bba572f9b0/audit_work/records/p22_statement_only_input.tex (4,237 bytes; independently verified SHA256 e74d64f01b7a90c58444621043075f54d2ebd6e3e5ccca151996dd94b706410b), and the expressly authorized statement-only amendment at /workspace/scratch/26bba572f9b0/audit_work/records/p22_statement_only_amendment.md (1,301 bytes; independently verified SHA256 273e35a654f1f88b0f945fae920931c2b4793c3c5645d0c3934b3186719df50e). The amendment asks to allow empty P in the first two statements and disconnected smooth projective C in the cover statement, without changing the displayed form of the bounds.

Before this document was frozen I did not open the target manuscript, source, PDF, abstract, proof overview, previous referee material, the incoming paper directory, sibling or root proof notes, or an agent-status listing. Public literature exposures, including irrelevant search snippets and failed accesses, are inventoried in the appendices. Reading a retrieved PDF's displayed extraction is distinguished there from reading its entire contents.

The cover argument was independently delegated, under the same isolation boundary, to /root/p22_fresh_reproof/cover_gate. Its completed note was read only after it had been frozen: /workspace/scratch/26bba572f9b0/audit_work/records/p22_cover_gate_child.md, 46,858 bytes, SHA256 dd87f2ef5a0ff4b089ddd97ec1b6d4de29a3513b76e0f026abd252cc537cd49d, mode 0444. The proof below includes that argument, rather than merely referring to the child note.

**Reconstruction verdict:** all three stated bounds, and both requested strengthenings, follow from the arguments below. A common, deliberately loose constant that the reconstruction permits for the first two statements is

\[
C_p=100(p+1)^2\log_p(p+4).
\]

No optimization is claimed. The cover bound retains exactly \((n!)^{2h}n^{2D}\).

The principal quantitative work is proved here: an invariant-lattice bound using the trace dual, an affine parameter space with \(O_p(fr^2(1+g+|P|+\sum d_x))\) variables and equation degrees bounded in terms of p alone, finite local jets implying exact formal equivalence, and constancy of the resulting global class on each irreducible parameter component. In the semilinear case the parameter period is \(f/|\operatorname{im}\chi|\) on the coefficient cover; this is essential to retain the stated exponent even when the field-character order is wild.

### Literature dependence and nearest-proof disclosure

This is statement-led, not literature-free. I read Kumar and Parameswaran's formal-orbifold discussion and the beginning and relevant coherent-bundle discussion of Esnault, Shusterman, and Srinivas's *Finite presentation of the tame fundamental group* during unsuccessful attempts to obtain a sufficiently small generator bound. The latter is a nearby invariant-bundle perspective, and that exposure is acknowledged. Neither its finite-presentation theorem nor an unproved quantitative strengthening is used below.

For the cover theorem, Saïdi (2004, Proposition 1.6) is the nearest proof ingredient. I read its statement and patching proof, independently opened the author's published text after receiving the child note, and rely on its non-Galois local–global lifting assertion. I do not claim independent discovery of that patching mechanism. The common-discriminant and specialization-injectivity arguments and the permutation count are supplied explicitly.

## 1. Imported theorems and their applicable hypotheses

The following are the substantive imports; the estimates and reductions following them are proved below.

| Import | Exact form used | Primary locator |
|---|---|---|
| Curve duality and Riemann–Roch | For a smooth projective curve and a vector bundle E, \(\chi(E)=\deg E+\operatorname{rk}(E)(1-g)\), and \(H^1(E)^\vee=H^0(E^\vee\otimes\omega)\). | Stacks Project, Lemma 53.5.2, Tag 0BS6, https://stacks.math.columbia.edu/tag/0BS6 |
| Trace dual and different | For a finite separable extension of complete DVR fraction fields, \(\{z:\operatorname{Tr}(zS)\subset R\}=\mathfrak D^{-1}\). | Stacks Project, Section 49.8 and Lemma 49.8.2, Tag 0BW0, https://stacks.math.columbia.edu/tag/0BW0 |
| Riemann–Hurwitz with the different | For a finite separable map of smooth projective curves, the degree of the different divisor supplies the ramification term. | Stacks Project, Section 53.12 and Lemma 53.12.2, Tag 0C1B, https://stacks.math.columbia.edu/tag/0C1B |
| Purity of the branch locus | A finite dominant map from a normal scheme to a regular locally Noetherian scheme, unramified in codimension one, is étale. | Stacks Project, Lemma 58.21.4, Tag 0BMB, https://stacks.math.columbia.edu/tag/0BMB; SGA 1, X.3.1 |
| Proper Künneth | If Y is proper connected over an algebraically closed k and T is connected locally Noetherian over k, \(\pi_1(Y\times_kT)=\pi_1(Y)\times\pi_1(T)\). | Grothendieck et al., SGA 1, X.1.7, https://arxiv.org/pdf/math/0206203, PDF pp. 218–220, extraction near lines 11540–11628 |
| Proper-curve generators | A smooth proper connected genus-g curve over algebraically closed k has \(2g\) topological generators for its étale fundamental group. | SGA 1, X.2.6, PDF p. 224, extraction lines 11827–11831 |
| Affine-curve cohomology | For an affine finite-type curve over algebraically closed k and a torsion abelian étale sheaf, \(H^j=0\) for \(j>1\). | Stacks Project, Theorem 59.83.10, Tag 03SC, https://stacks.math.columbia.edu/tag/03SC |
| Group/étale comparison | Cartan–Leray for a finite Galois étale cover; for a smooth affine curve over algebraically closed k, cohomology of a finite locally constant prime-to-p module agrees with continuous fundamental-group cohomology. | Milne (2013), Theorem 14.9 and Theorem 14.14, with the no-p-torsion convention immediately preceding Proposition 14.12, pp. 96–98, https://www.jmilne.org/math/CourseNotes/LEC.pdf |
| Local tame quotient | The absolute Galois group of k((t)) has a normal wild pro-p subgroup and procyclic prime-to-p tame quotient. | Stacks Project, Lemma 58.13.5, Tag 0BUA, https://stacks.math.columbia.edu/tag/0BUA |
| Degree of an abelian-variety endomorphism | \(\deg u=\det(T_\ell u)\), and its characteristic polynomial has integer coefficients, for \(\ell\ne p\). | Mumford, *Abelian Varieties*, §19, Theorem 4, pp. 180–182; original-text scan https://djvu.online/file/2tC7xp3dbqGCh |
| Affine Bézout | The sum-of-component-degrees convention satisfies \(\deg(V\cap W)\le\deg V\deg W\), over any algebraically closed field. | Heintz (1983), Theorem 1, p. 251, DOI 10.1016/0304-3975(83)90002-6; original-text mirror https://www.academia.edu/76016550/Definability_and_fast_quantifier_elimination_in_algebraically_closed_fields |
| Base-curve lifting | A smooth projective curve over k lifts smoothly and projectively to W(k). | SGA 1, III.7.3–7.4, PDF p. 85 |
| Non-Galois cover patching | A finite generically separable cover of the special fibre of a proper flat complete-DVR curve lifts with prescribed compatible completed local lifts at its branch points. | Saïdi (2004), Proposition 1.6, pp. 111–112, https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/algebra.pdf |
| Riemann existence | For a finite-type complex scheme, finite étale algebraic and analytic covers are equivalent. | SGA 1, XII.5.1, PDF p. 266 |
| Genus constancy | Euler characteristic is locally constant in a proper finitely presented flat family for a finitely presented flat sheaf. | Stacks Project, Lemma 36.32.2, Tag 0B9T, https://stacks.math.columbia.edu/tag/0B9T |

Usual elementary properties of vector bundles on smooth curves, finite étale descent, finite normalization for excellent schemes, and complete DVRs are also used. The required special instances and numerical consequences are explained at their use. In particular, neither a general bounded-ramification counting theorem, a presentation theorem for a wild orbifold group, a finite-field model of X, nor a local lifting theorem for wild group actions is imported.

## 2. A local integral descent estimate

Let \(R=k[[t]]\), let \(L/K\) be finite Galois with group I, let S be its valuation ring, and let \(e=[L:K]\), \(\delta=v_L(\mathfrak D_{L/K})\). Residue fields are k, so the extension is totally ramified. Let I act semilinearly on \(S\otimes_k k^r\) using an arbitrary finite-dimensional k-representation. Put

\[
M=(S\otimes_k k^r)^I,\qquad
a=\left\lceil\frac{\delta}{e}\right\rceil.
\]

Then M is a free rank-r R-lattice in the descended K-space, and

\[
t^a S^r\ \subset\ S M\ \subset\ S^r. \tag{2.1}
\]

Here and below SM means the image of \(S\otimes_RM\). To prove the nontrivial inclusion, choose an R-basis \(x_j\) of S and its trace-dual K-basis \(y_j\). The trace-dual characterization of the different gives \(y_j\in\mathfrak D^{-1}\), hence \(t^ay_j\in S\). The separability idempotent identity is

\[
\sum_j x_j\,g(y_j)=
\begin{cases}1&g=1,\\0&g\ne1.\end{cases}
\]

For \(w\in S^r\), with the diagonal semilinear action, it follows that

\[
t^aw=\sum_jx_j\left(\sum_{g\in I}g(t^ay_jw)\right).
\]

The inner sum is integral and I-invariant. This proves (2.1) without division by \(|I|\), which may be divisible by p. Ordinary Galois descent over fields shows rank r; torsion-free finite R-modules are free.

Consider a p-Frobenius map between two such lattices arising by coefficient-Frobenius twist of the representation. It is integral. Raising (2.1) to p-th powers shows that the S-span of its image contains \(t^{pa}S^r\). Since a descended R-basis of the image is I-invariant, its S-span intersects the descended K-space in exactly that image: coefficients in S fixed by I lie in R. Consequently, in integral bases, its matrix B satisfies

\[
B\in M_r(R),\qquad B^{-1}\in t^{-pa}M_r(R). \tag{2.2}
\]

These are uniform bounds in the rank and the local Galois group.

For a tower of these complete fields \(L/M/K\), the derivative formula for the different gives

\[
\frac{\delta(L/K)}{e(L/K)}
=\frac{\delta(M/K)}{e(M/K)}
 +\frac{1}{e(M/K)}
   \frac{\delta(L/M)}{e(L/M)}. \tag{2.3}
\]

One can check (2.3) directly by writing \(t=F(s)\), \(s=G(u)\) and taking the u-valuation of \(F'(G(u))G'(u)\). Thus it does not require tame ramification.

## 3. Global invariant bundles and their slopes

First consider a linear representation \(\rho:\pi_1(U)\to\mathrm{GL}_r(\mathbf F_q)\), where P is nonempty. Let \(\pi:Z\to X\) be its connected finite Galois splitting cover, with group G. For \(i=0,\ldots,f-1\), apply coefficient Frobenius to the representation i times, and form

\[
E_i=(\pi_*\mathcal O_Z\otimes_k k^r)^G .
\]

The action combines the cover action and the indicated representation. Each \(E_i\) is a vector bundle on X. There are maps

\[
\Phi_i:F_X^*E_i\longrightarrow E_{i+1},\qquad i\pmod f, \tag{3.1}
\]

which are isomorphisms on U. Their composition has period f, since coefficients lie in \(\mathbf F_q\).

At x, let \(\Delta_x\) be the actual normalized different of the prescribed local splitting field, and set

\[
a_x=\lceil\Delta_x\rceil,\quad A=\sum_{x\in P}a_x,\quad
T_x=pa_x.
\]

We have

\[
A\le |P|+\sum_xd_x. \tag{3.2}
\]

The local estimate gives global inclusions on Z

\[
\mathcal O_Z\!\left(-\pi^*\sum_xa_xx\right)^r
\ \subset\ \pi^*E_i\ \subset\ \mathcal O_Z^r. \tag{3.3}
\]

For every subbundle F of \(E_i\), pulling back its determinant and using the right inclusion yields \(\deg F\le0\). Dualizing (3.3) gives the analogous upper bound A on slopes of \(E_i^\vee\). Therefore every Harder–Narasimhan slope of \(E_i\) lies in

\[
[-A,0],\qquad -rA\le\deg E_i\le0. \tag{3.4}
\]

This slope argument uses only determinants of subbundles and the fact that finite pullback multiplies their degrees; no preservation of semistability under a ramified pullback is asserted.

Fix formal bases of the canonical local bundles associated with the given complete local representations. Write \(A_{x,i}(t)\) for their Frobenius matrices. By (2.2),

\[
A_{x,i}\in M_r(k[[t]]),\qquad A_{x,i}^{-1}\in t^{-T_x}M_r(k[[t]]).
\]

Let \(\ell_{x,i}\) be the valuation of their determinant, and
\(R_i=\sum_x\ell_{x,i}x\). These divisors are fixed by the complete local type, not by the chosen global representation. If \(D_i=\det E_i\), then

\[
D_{i+1}\simeq D_i^{\otimes p}\otimes\mathcal O_X(R_i). \tag{3.5}
\]

Iterating gives a fixed equation for \(D_0^{q-1}\). Hence there are at most \((q-1)^{2g}\) determinant tuples. Indeed the degree is forced, and a nonempty fibre is a torsor under \(\operatorname{Pic}^0(X)[q-1]\); multiplication by q−1 is étale of degree \((q-1)^{2g}\).

## 4. A quantitative parameter lemma for twisted Frobenius cycles

It is useful to prove the construction in a slightly more general form. Let Y be a smooth projective connected curve of genus G, let Qset be a nonempty finite set of s points, and let \(\sigma\) be a finite-order k-automorphism preserving Qset. Fix an integer \(a\ge1\). Consider cycles of rank-r bundles

\[
F_Y^*E_i\longrightarrow E_{i+1}\quad(0\le i<a-1),\qquad
F_Y^*E_{a-1}\longrightarrow\sigma^*E_0. \tag{4.1}
\]

Assume the following fixed local conditions:

1. every bundle has all slopes in \([-A,0]\);
2. at each \(y\in Qset\), the complete integral cycle is prescribed, including the \(\sigma\)-closing identifications;
3. its matrices are integral and their inverses have poles at most \(T_y=p a_y\), where \(A=\sum_ya_y\), and \(a_y\) is constant on \(\sigma\)-orbits.

The intended linear case has \(a=f\), \(\sigma=1\). The intended semilinear case will be constructed in Section 8. Its cycles, together with the fixed coefficient cover, represent exactly the required semilinear local systems.

### 4.1. The determinant tuples

The local determinant lengths fix effective divisors \(R_i\). Their relations have the form (3.5), with the final determinant replaced by \(\sigma^*D_0\). Thus

\[
\sigma^*D_0\simeq D_0^{\otimes p^a}\otimes L_{\rm fixed}. \tag{4.2}
\]

The degree is forced. On \(\operatorname{Pic}^0(Y)\), the endomorphism
\([p^a]-\sigma^*\) has finite kernel: if \(\sigma^m=1\), multiplication by \(p^{am}-1\) annihilates its kernel, by the polynomial identity for \(T^m-1\). Since \(p^{am}-1\) is prime to p, the kernel is finite étale. It follows that the endomorphism is an isogeny.

On an \(\ell\)-adic Tate module, every eigenvalue of \(\sigma^*\) is a root of unity. Mumford's degree theorem therefore gives

\[
\#\ker([p^a]-\sigma^*)(k)
\le \deg([p^a]-\sigma^*)
\le(p^a+1)^{2G}\le p^{4aG}. \tag{4.3}
\]

This argument remains valid if the order of \(\sigma\) is divisible by p. Fix one of the at most \(p^{4aG}\) determinant tuples for the rest of the construction.

If r=1, this already suffices. For fixed determinant line bundles and fixed zero divisors, two nonzero maps in (4.1) differ by constants in \(k^\times\). Successive scalar bundle automorphisms remove them; the closing equation requires only a \((p^a-1)\)-st root in the algebraically closed field k. Thus there is at most one cycle class for each such determinant tuple. Henceforth assume \(r\ge2\).

### 4.2. Present every bundle by an extension with few parameters

Put

\[
m_0=4p(A+G+1),
\]

and choose a k-point Q away from Qset. If \(E\) has slopes in \([-A,0]\), then \(E(m_0Q)\) is globally generated. Indeed, duality shows \(H^1(E(m_0Q-y))=0\) for every y: the maximum slope of the dual tensor \(\omega\) is at most \(A-m_0+1+2G-2<0\). The evaluation sequence then proves generation.

Choose \(r-1\) sections independent at every point. Such a choice exists: at a fixed point, rank failure for an \(r\times(r-1)\) matrix has codimension two; the incidence over a one-dimensional curve has codimension at least one in the space of choices. The resulting quotient is an invertible sheaf. Therefore every \(E_i\) has a presentation

\[
0\longrightarrow S_i=\mathcal O_Y(-m_0Q)^{r-1}
\longrightarrow E_i
\longrightarrow L_i=D_i((r-1)m_0Q)\longrightarrow0. \tag{4.4}
\]

All such extensions are parametrized by the vector space
\(H^1(S_i\otimes L_i^{-1})\). Since \(-rA\le\deg D_i\le0\), Riemann–Roch gives

\[
\dim H^1(S_i\otimes L_i^{-1})
\le r^2(m_0+G+1). \tag{4.5}
\]

Different presentations of the same bundle are allowed. We need a covering parameter space, not a fine moduli space.

For the closing arrow, replace the target \(S_0,L_0\) by their \(\sigma\)-pullbacks. Their degrees are unchanged. Choose two affine opens covering Y, each the complement of a finite \(\sigma\)-orbit outside Qset, with the two orbits disjoint. They can be chosen to contain Q and its orbit in one of the omitted sets. Every extension (4.4) splits on both affine opens. Choose fixed linear Čech representatives for the extension classes. The extension cocycles \(e_i\) depend linearly on their coordinates.

### 4.3. Parametrize the maps without equations whose degree grows with r

For an arrow, let \(S,L\) denote its source factors before Frobenius and \(S',L'\) its target factors. With respect to the local splittings, write its matrix in blocks

\[
\begin{pmatrix} B_{11}&B_{12}\\B_{21}&B_{22}\end{pmatrix}.
\]

Set \(C=B_{21}\), a global section of
\(\mathcal Hom(F_Y^*S,L')\). If the target cocycle is \(e'\) and the Frobenius source cocycle is \(e^{[p]}\), the two-chart compatibility equations, with a consistent transition convention, are

\[
\delta B_{11}=e'C,\qquad
\delta B_{22}=-Ce^{[p]},\qquad
\delta B_{12}=e'B_{22,W}-B_{11,V}e^{[p]}. \tag{4.6}
\]

The lower-left block is already global. A direct multiplication of the two triangular transition matrices proves (4.6); no inverses of parameter-dependent matrices occur.

The numerical choice of \(m_0\) ensures

\[
\begin{aligned}
H^1(\mathcal Hom(F_Y^*S,S'))&=0,\\
H^0(\mathcal Hom(L^{\otimes p},L'))&=0,\\
H^0(\mathcal Hom(L^{\otimes p},S'))&=0.
\end{aligned} \tag{4.7}
\]

For example,
\[
\deg L'-p\deg L
\le prA-(p-1)(r-1)m_0<0.
\]
The first line of (4.7) follows because each relevant line bundle has degree \((p-1)m_0>2G-2\). These degree computations also hold with the \(\sigma\)-twisted target.

Here is an explicit algebraic way to use (4.6). For each fixed Čech complex, choose a k-linear projection of one-cochains onto \(H^1\), and a k-linear right inverse of the coboundary on its image. Extend the latter linearly to all one-cochains. Only finite-dimensional polynomial spans are ever used, so each output is a finite collection of polynomials in the parameter coordinates.

Choose C freely. The first equation then has a particular solution bilinear in \(e'\) and C, plus an arbitrary global section of \(\mathcal Hom(F_Y^*S,S')\). The second equation has a solution exactly when its cohomology projection vanishes; if so the solution is unique by (4.7), and has polynomial degree at most \(p+1\). The third has the analogous cohomology obstruction and a unique solution, of degree at most \(p+2\). The obstruction equations have degree at most \(p+2\).

The number of free coordinates for C and the free part of \(B_{11}\) is at most

\[
(r-1)((r-1+p)m_0+1)
 +(r-1)^2((p-1)m_0+1).
\]

Together with (4.5), all bundle and map coordinates for all a arrows number at most

\[
a r^2(2p+3)(m_0+G+1). \tag{4.8}
\]

This construction covers every global map between every presentation (4.4). It defines actual universal bundles and maps, because the imposed Čech obstructions are precisely the gluing conditions. Absolute Frobenius on the parameter coordinates is represented by taking their p-th powers. The coefficients of the polynomials can be arbitrary elements of k.

### 4.4. Finitely many local jets impose the entire complete local type

At y write \(A_i(t)\) for the fixed local model and \(B_i(t)\) for the universal map. All these bundles split on the first chosen affine open, which contains Qset; hence fixed formal bases can be used, independent of the extension parameters. Put

\[
M_y=2T_y+2=2pa_y+2.
\]

For each vertex introduce an \(r\times r\) matrix \(H_i(t)\) modulo \(t^{M_y}\), and an inverse matrix \(J_i\) for its constant coefficient. Impose

\[
H_{i+1}B_i\equiv A_iH_i^{[p]}\pmod{t^{M_y}},
\qquad H_i(0)J_i=I. \tag{4.9}
\]

For the closing arrow, the left side uses the appropriate \(\sigma\)-pullback of \(H_0\) at the point \(\sigma(y)\). Its coefficients still depend linearly on the jet variables; \(\sigma\) is fixed. The equation degrees are at most \(p+3\). The number of additional coordinates is

\[
a r^2\sum_y(M_y+1)=a r^2(2pA+3s). \tag{4.10}
\]

The following contraction proves that (4.9) is equivalent to an exact formal isomorphism whenever its constant terms are invertible. This is valid over every k-algebra R of parameters, not just at k-points.

Lift each truncated H to a matrix in \(R[[t]]\). Write
\(H_{i+1}B_i-A_iH_i^{[p]}=t^{M_y}E_i\). Because \(A_i^{-1}\) has poles at most \(T_y\), the factorization

\[
H_{i+1}B_i
=A_i\bigl(H_i^{[p]}+t^{M_y}A_i^{-1}E_i\bigr)
\]

shows that \(B_i^{-1}\) also has poles at most \(T_y\). Starting from the lifted H, iterate

\[
\mathcal T(H)_{i+1}=A_iH_i^{[p]}B_i^{-1}, \tag{4.11}
\]

with the evident inverse \(\sigma\)-pullback on the closing coordinate. The first correction has valuation at least \(M_y-T_y=T_y+2\). If two successive iterates differ to order v, the next difference has order at least \(pv-T_y\). Since \(T_y+2>T_y/(p-1)\), these orders tend to infinity. The iterates converge t-adically to invertible matrices satisfying the exact equations. The \(\sigma\)-pullback preserves valuations, and the \(T_y\) are orbit-constant, so it does not affect the contraction.

Thus the parameter family has the prescribed entire local Frobenius cycle over the whole parameter ring. Merely specifying conductor lengths would not give this conclusion.

### 4.5. The maps are automatically invertible away from Qset

At every k-point of the parameter space, (4.9) makes each determinant nonzero and gives exactly its fixed local divisor \(R_i\) on Qset. The determinant line bundle was fixed using (4.2) and the intermediate determinant relations, so its degree is exactly \(\deg R_i\). A nonzero global section cannot have additional zeros. Thus every map is invertible off Qset.

The same holds for the universal family: its noninvertibility locus off Qset is a closed subset of a finite-type k-scheme; if nonempty it has a closed k-point, contradicting the preceding fibre argument. This is why no determinant-nonvanishing polynomial of degree growing with r has to be inserted.

### 4.6. Number of irreducible components

Combining (4.8) and (4.10), the affine parameter scheme lies in an affine space of dimension

\[
\begin{aligned}
N&\le ar^2\bigl((2p+3)(m_0+G+1)+2pA+3s\bigr)\\
 &\le K_p ar^2(1+G+s+A),\\
K_p&=8p^2+16p+6.
\end{aligned} \tag{4.12}
\]

It is cut out by equations of degree at most \(p+3\). The number of equations is irrelevant here.

For clarity, the standard component consequence of affine Bézout is derived rather than attributed to a different characteristic-zero theorem. If a subset of affine N-space is cut out by polynomials of degree at most d, start with affine space. At each step take a generic k-linear combination of the defining polynomials that is nonzero on every current irreducible component not wholly contained in the desired subset. Such a choice exists because k is infinite and there are only finitely many components. Retain components already contained in the subset and intersect the others with this hypersurface. Each unfinished positive-dimensional component drops dimension; each unfinished zero-dimensional component can be removed. Bézout multiplies the sum of degrees by at most d at a cutting step, while retained components do not increase that bound. After at most N cuts all target components have appeared; any remaining extraneous points are removed without increasing degree. Thus the number of irreducible components is at most \(d^N\); using \((d+1)^N\) is a harmless weaker bound.

We will use

\[
\#\operatorname{Irr}(S_{\rm param})\le(p+4)^N. \tag{4.13}
\]

It remains to show that one component cannot account for arbitrarily many global classes. That is the purpose of the next section.

## 5. Why each parameter component carries one global class

### 5.1. From Frobenius bundles to finite local systems

An ordinary f-cycle on U gives, by composition, an isomorphism
\(F_U^{f*}E_0\simeq E_0\). Its fixed vectors form an étale locally constant \(\mathbf F_q\)-vector space of dimension r. Here is a direct local verification. In a trivialization, the fixed-vector equations are

\[
v_j^q=\sum_\ell a_{j\ell}v_\ell
\]

with A invertible. The quotient algebra is finite free of rank \(q^r\): division by the monic equations gives the basis of monomials with each exponent below q (or use the relatively prime leading monomials). Its Jacobian is \(-A\), hence invertible, so it is finite étale. Geometric fibres are r-dimensional \(\mathbf F_q\)-spaces. They span the bundle fibre over its algebraically closed field: if a basis of their span had only d members, chosen among fixed vectors, every fixed vector would have its coordinates in \(\mathbf F_q\), giving only \(q^d\) fixed vectors and forcing \(d=r\). This also proves that tensoring the fixed-vector sheaf with the structure sheaf recovers the original unit bundle. The construction respects changes of basis and all parameter base changes. Choosing frames identifies such local systems with conjugacy classes of representations into \(\mathrm{GL}_r(\mathbf F_q)\).

For the coefficient-cover cycles in Section 8, finite étale pushforward produces an ordinary p-Frobenius bundle of rank fr with an action of the fixed locally constant field algebra \((\mathbf F_q)_\chi\). The same fixed-vector argument gives a rank-r module local system over that field algebra. Its isomorphisms are linear over the fixed algebra, so they correspond to conjugation by \(\mathrm{GL}_r(\mathbf F_q)\), not by the full semilinear group. This equivalence and its local version are detailed in Section 8.1.

### 5.2. A constancy lemma with exact local gauges

Let S be a finite-type k-scheme and let \(\mathcal V\) be one of these finite local systems on \(U\times S\), including its finite algebra/module structure when present. Suppose, at every missing point x, its formal restriction is isomorphic over the whole parameter base to a fixed local model. Then the isomorphism class of \(\mathcal V_s\) is constant on each irreducible component of S.

First prove the assertion over a connected regular curve T, or over the spectrum of an excellent DVR R that is a k-algebra. Choose one global representation with the fixed local types, if the set is nonempty, and let \(Z\to X\) be its connected finite Galois splitting cover with group G. Its completed fields contain the splitting fields of every prescribed local model. Pull \(\mathcal V\) back to \(Z^\circ\times T\), where \(Z^\circ\) is the inverse image of U. Normalize \(Z\times T\) in the resulting finite étale algebra.

This normalization is finite because the base is excellent. The base is regular: Z is smooth over k and T is regular. At every codimension-one point outside the boundary it is already étale. At a generic point of a boundary component \(\{z\}\times T\), the uniform formal gauge identifies it with the fixed local system, which becomes trivial after the fixed completed extension at z. Thus the normalization is unramified at that codimension-one point as well. Purity makes it finite étale on all of \(Z\times T\).

The G-action expressing descent on \(Z^\circ\times T\) extends uniquely to the normalization. So do the finite vector-space and field-algebra operations: maps of normal finite covers extend from their generic algebras. Proper Künneth now applies to \(Z\times T\). After a finite étale surjective base change of T killing the finite image of \(\pi_1(T)\), the cover becomes a constant cover pulled back from Z. Under this trivialization, all its G-descent maps and finite operations are constant as well. Indeed a morphism between two constant finite étale covers of \(Z\times T\), with T connected, is exactly a \(\pi_1(Z)\)-equivariant map between their finite fibres; there is no remaining parameter dependence. Descending back over \(Z^\circ\to U\), all geometric fibres of \(\mathcal V\) are therefore isomorphic as the specified structured local systems.

To pass from this trait assertion to an arbitrary irreducible finite-type S, replace S by its reduction and let \(\eta\) be its generic point. For every closed point s of a positive-dimensional S there is an excellent DVR R, with fraction field k(S), mapping to S, whose generic point maps to \(\eta\) and whose closed point maps to s. One construction is to normalize the blow-up of the maximal ideal at s and take the local ring at a generic point of an exceptional divisor; in dimension one use a branch of the normalization. The normalized blow-up is finite type and excellent, and the indicated codimension-one local ring is a DVR. Apply the preceding result after pullback to this trait. It identifies the fibre at s, after algebraic closure of the residue field, with the common geometric generic fibre. Hence every closed fibre of S has the same class. Isomorphism of two k-defined finite covers after an algebraically closed extension implies isomorphism over k: their finite-type Isom scheme then has a geometric point and therefore a k-point. The zero-dimensional case is immediate.

This proves the lemma. It also explains why a mere pointwise conductor condition would be insufficient: the uniform formal gauges are what eliminate possible boundary ramification in the family.

### 5.3. The resulting quantitative cycle bound

Every desired global object occurs in one of the parameter spaces constructed in Section 4. Every irreducible component contributes at most one class by Section 5.2, and every component of a nonempty finite-type k-scheme has a k-point. Combining (4.3), (4.12), and (4.13), the number of classes is at most

\[
p^{B_p\,a r^2(1+G+s+A)},\qquad
B_p=K_p\log_p(p+4)+4. \tag{5.1}
\]

The determinant contribution \(p^{4aG}\) is absorbed because \(r\ge1\) and \(G\le1+G+s+A\). The direct rank-one argument in Section 4.1 satisfies the same estimate.

No separate pre-existing finiteness theorem was needed to justify the component count; constancy establishes that finiteness within the proof.

## 6. The linear theorem for nonempty P

Apply (5.1) to the canonical bundles in Section 3, with \(Y=X\), \(G=g\), \(a=f\), \(\sigma=1\), and \(s=|P|\). Define

\[
W=1+g+|P|+\sum_xd_x.
\]

By (3.2),
\[
1+g+|P|+A\le2W.
\]
Thus

\[
\#\{\text{linear classes with the fixed local types}\}
\le p^{2B_pf r^2W}=q^{2B_pr^2W}. \tag{6.1}
\]

Every class counted is present because its canonical invariant bundles satisfy (3.3), every such bundle has a presentation (4.4), its actual Frobenius maps satisfy (4.6), and its complete local conjugacy supplies integral formal gauges whose finite truncations satisfy (4.9). Conversely, the parameter spaces only give the prescribed local types, by the contraction argument.

An empty fibre needs no construction. The chosen splitting cover in the constancy proof can have very large degree; that degree never enters the number of coordinates or any exponent.

## 7. Projective lifting and local refinements

### 7.1. Why affine projective representations lift

Let A be any finite abelian \(\pi_1(U)\)-module of order prime to p. Then

\[
H^2_{\mathrm{cont}}(\pi_1(U),A)=0. \tag{7.1}
\]

Here is the passage from étale cohomology to continuous group cohomology, to make the lifting step explicit. The natural map in degree two is injective. For a finite Galois cover trivializing A, the Cartan–Leray five-term sequence (Milne, 2013, Theorem 14.9) identifies any kernel class with a transgression of an \(H^1\)-class on that cover. Such an \(H^1\)-class is a torsor under a finite locally constant group and is killed by a further finite étale cover. On taking the directed limit over these covers, the kernel vanishes. The target \(H^2_{\mathrm{\acute et}}(U,A)\) is zero by the affine-curve cohomology theorem, proving (7.1). Equivalently, Milne's Theorem 14.14 supplies the full comparison under exactly our prime-to-p coefficient hypothesis.

Pulling back a finite group extension with abelian kernel A along a representation gives its usual continuous \(H^2\)-obstruction to a splitting. Therefore

\[
1\to\mathbf F_q^\times\to\mathrm{GL}_r(\mathbf F_q)
\to\mathrm{PGL}_r(\mathbf F_q)\to1
\]

shows that every projective representation of \(\pi_1(U)\) lifts to a linear one.

The same applies to

\[
1\to\mathbf F_q^\times\to
\Gamma\mathrm L_r(\mathbf F_q)\to
\mathrm P\Gamma\mathrm L_r(\mathbf F_q)\to1, \tag{7.2}
\]

where \(\Gamma\mathrm L_r=\mathrm{GL}_r\rtimes\Gamma_q\). The action on the kernel is the prescribed field character \(\chi\); centrality is not asserted or needed. A lift automatically has the same field projection.

### 7.2. Number of local lift types

Fix an actual local projective homomorphism, and one lift if it exists. All lifts of that homomorphism differ by a continuous 1-cocycle with values in \(\mathbf F_q^\times\), with action given by the local field character. Modulo scalar conjugacy, their set is a torsor under

\[
H^1(G_{k((t))},(\mathbf F_q^\times)_\chi).
\]

Its cardinality is at most \(q-1\). To see this even for a wild field character, let Pwild be wild inertia. Since Pwild is pro-p and the finite module has prime-to-p order, \(H^1(Pwild,A)=0\), by the finite-group averaging argument on the relevant continuous finite quotients. Inflation–restriction reduces to the tame procyclic quotient acting on \(A^{Pwild}\). A continuous cocycle on a procyclic group is determined by the value at a topological generator, so there are at most \(|A^{Pwild}|\le q-1\) cohomology classes.

Consequently one local projective conjugacy type has at most q linear-subgroup conjugacy lift types. Choosing a different representative of the projective class causes no increase: every projective conjugating element lifts to a linear one. For s points there are at most \(q^s\) tuples of local lift types.

If \(L'\) is the splitting field of a lift and L that of its projectivization, then \(L'/L\) has Galois group in \(\mathbf F_q^\times\), hence is tame. Formula (2.3) yields

\[
\Delta(L'/K)
=\Delta(L/K)+\frac{e(L'/L)-1}{e(L'/L)e(L/K)}
\le\Delta(L/K)+1. \tag{7.3}
\]

Applying (6.1) with \(d_x+1\), and multiplying by \(q^s\), proves the projective part of the first theorem. It is not necessary to lift each local choice arbitrarily and then force a global lift; it suffices to classify the local types of the global lifts which actually exist.

## 8. The fixed field-character theorem, including wild field order

### 8.1. The coefficient cover and the shorter twisted cycle

Work first with \(\Gamma\mathrm L_r(\mathbf F_q)\), fixed projection \(\chi\), and conjugation by \(\mathrm{GL}_r(\mathbf F_q)\). Put

\[
m=|\operatorname{im}\chi|,\qquad a=f/m.
\]

The connected cyclic finite étale cover \(Y^\circ\to U\) defined by \(\ker\chi\) has degree m; let \(Y\to X\) be its smooth projective completion. Choose its deck generator \(\sigma\) compatibly with the generator \(\varphi^a\) of \(\operatorname{im}\chi\), where \(\varphi(c)=c^p\). Reversing this convention replaces \(\sigma\) by \(\sigma^{-1}\) and changes nothing below.

A semilinear representation with this fixed field character is precisely a locally constant rank-r module over the fixed locally constant field algebra

\[
\mathcal A=(\mathbf F_q)_\chi.
\]

Its underlying \(\mathbf F_p\)-local system has rank fr. Tensoring \(\mathcal A\) with \(\mathcal O_U\) gives a finite étale algebra of rank f. Its f embeddings into k form a set on which \(\operatorname{im}\chi\) has a orbits, each of size m. Therefore its spectrum is the disjoint union of a copies of \(Y^\circ\).

The p-Frobenius operator on the associated unit bundle cycles these a components; after a steps, the last component is identified with the first by \(\sigma\). This is the unit operator on the coefficient algebra, not a claim that the absolute Frobenius of a scheme permutes its connected components. Explicitly, on a trivializing étale cover write the embedding evaluations as
\(\operatorname{ev}_j(c\otimes b)=c^{p^j}b\), for \(j\in\mathbf Z/f\mathbf Z\). The semilinear unit operator is \(c\otimes b\mapsto c\otimes b^p\), so
\(\operatorname{ev}_j(\Phi(z))=\operatorname{ev}_{j-1}(z)^p\). It sends the j-th idempotent to the \((j+1)\)-st. Quotienting the labels by the shifts of size a from the character cover gives the asserted a-step cycle and deck closing map. Accordingly, the module data are exactly rank-r bundles on \(Y^\circ\) with

\[
F_Y^*E_i\simeq E_{i+1}\ (i<a-1),\qquad
F_Y^*E_{a-1}\simeq\sigma^*E_0. \tag{8.1}
\]

This assertion can be checked without choosing a section of \(\pi_1(U)\to\operatorname{im}\chi\). Push the a bundles forward along the finite étale cover and take their direct sum. Frobenius pullback commutes with finite étale base change, and \(\pi_*\sigma^*E_0=\pi_*E_0\), so (8.1) gives a p-unit bundle of rank fr on U. The algebra of the a cover components acts on it; the cyclic Frobenius compatibility is exactly the compatibility with the unit structure on \(\mathcal A\). Taking fixed vectors recovers a rank-r \(\mathcal A\)-module local system. Conversely, decompose an \(\mathcal A\)-module unit bundle over these components. These constructions are inverse and respect base changes and isomorphisms.

In particular, retaining the closing arrow in (8.1) retains the full semilinear descent. Merely counting the restrictions of representations to \(\ker\chi\) would not establish the theorem. Module isomorphisms preserve the fixed algebra \(\mathcal A\), so they give exactly conjugation by the linear subgroup.

For a given global representation, construct the canonical integral bundles on Y using the finite linear splitting cover over \(Y^\circ\). The trace argument and the slope argument from Sections 2–3 apply on Y. Their Frobenius maps close as in (8.1), because the original finite semilinear representation supplies that closing identification.

At all points above a given x, use the canonical local data obtained from the full semilinear local homomorphism and the fixed coefficient cover. The last local arrow includes its \(\sigma\)-identification. The equations (4.9), including that arrow and the permutation of points by \(\sigma\), therefore impose the full local semilinear type. They do not merely impose the linear restriction. This follows also from the local version of the inverse constructions in the preceding paragraph, applied over \(k((t_x))\) and over a parameter ring. Thus Section 5 applies to these parameter families with their fixed algebra structure.

### 8.2. The cancellation in the ramification calculation

Let G be the genus of Y, and let \(s_Y\) be the number of points above P. At x, let \(e_x\) be the inertia order of the coefficient cover and let \(c_x\) be the normalized different of its completed extension. Let \(\Delta_x\) be the normalized different of the full semilinear local splitting field. Then

\[
0\le c_x\le\Delta_x\le d_x,\qquad
\#\{y:y\mid x\}=m/e_x.
\]

The splitting field of the restricted linear representation over \(K_y\) has normalized different, by (2.3),

\[
\Delta_y=e_x(\Delta_x-c_x). \tag{8.2}
\]

These values are constant on the deck orbits. Set \(a_y=\lceil\Delta_y\rceil\) and \(A_Y=\sum_ya_y\). Then

\[
A_Y\le m\sum_x(\Delta_x-c_x)+s_Y
\le m\sum_x(d_x-c_x)+s_Y,\qquad s_Y\le m|P|. \tag{8.3}
\]

Riemann–Hurwitz, with the different rather than the tame expression, says

\[
2G-2=m\left(2g-2+\sum_xc_x\right). \tag{8.4}
\]

Consequently, for \(W=1+g+|P|+\sum_xd_x\),

\[
\begin{aligned}
1+G+s_Y+A_Y
&\le 2+m\left(g-1+2|P|+\sum_xd_x-\tfrac12\sum_xc_x\right)\\
&\le 2mW. \tag{8.5}
\end{aligned}
\]

Apply (5.1) with period \(a=f/m\) on Y. Equations (8.3)–(8.5) give

\[
\#\{\Gamma\mathrm L\text{ classes with fixed }\chi
\text{ and linear local conjugacy}\}
\le p^{2B_p(f/m)m r^2W}
=q^{2B_pr^2W}. \tag{8.6}
\]

No division by m, averaging over a cyclic group of order m, or tame hypothesis occurs. The cancellation of m against the shorter period a is the precise reason that an extra factor f or m does not enter the exponent.

### 8.3. Projectivization and full local semilinear conjugacy

Lift a projective-semilinear representation by (7.1)–(7.2). There are at most \(q^{|P|}\) tuples of local linear lift types, and the bounds on normalized differents increase by at most one at each point. Therefore (8.6) proves the projective-semilinear bound with linear-subgroup local conjugacy, still with global conjugation allowed only in \(\mathrm{PGL}_r(\mathbf F_q)\).

One full semilinear conjugacy class splits into at most
\([\mathrm P\Gamma\mathrm L:\mathrm{PGL}]=f\)
linear-subgroup conjugacy classes. Thus allowing full local semilinear conjugacy multiplies the count by at most \(f^{|P|}\le q^{|P|}\). It does not change the required form of the bound.

Numerically, all the preceding linear, projective, and semilinear estimates are bounded by

\[
q^{(4B_p+2)r^2W}.
\]

Since \(K_p\le8(p+1)^2\) and \(\log_p(p+4)\ge1\), the constant \(C_p=100(p+1)^2\log_p(p+4)\) stated at the beginning is more than sufficient.

## 9. The empty-P amendment for the first two theorems

If \(P=\varnothing\), the affine lifting argument and the jet parameter construction are unnecessary. SGA 1, X.2.6 gives \(2g\) topological generators for \(\pi_1(X)\).

For a finite linear or projective group H, every homomorphism is determined by their images, so the number of homomorphisms, and hence of conjugacy classes, is at most

\[
|H|^{2g}\le q^{2gr^2}.
\]

For a fixed field character, the image of each generator has its field component fixed and has at most \(|\mathrm{PGL}_r(\mathbf F_q)|\le q^{r^2}\) choices. The same \(q^{2gr^2}\) bound follows even for conjugation only by the linear subgroup. This proves both strengthenings with the same displayed shape. It includes \(g=0\), when the fundamental group is trivial and the count is one for the only possible character.

## 10. The complete-local-algebra cover theorem

We prove the stronger version allowing a disconnected smooth projective source C. Every component has positive degree over E because the map is finite and both source and target are curves of pure dimension one. Write

\[
N(E,B,(A_b),n)
\]

for the number of E-isomorphism classes in question.

### 10.1. Lift each local algebra as an ordinary cover

Suppose first that \(\operatorname{char}k=p>0\). Set \(R=W(k)\), with fraction field K. The algebraically closed k is perfect, so R is a complete DVR with residue k and characteristic-zero fraction field.

Write a prescribed local algebra as a product of its complete DVR factors:

\[
A_b=\prod_{j=1}^{m_b} k[[s_{b,j}]],\qquad
t_b\longmapsto F_{b,j}(s_{b,j}).
\]

The identification of each factor with a power-series ring follows by expansion in a uniformizer, using its given coefficient field k. Write

\[
F_{b,j}(s)=s^{e_{b,j}}u_{b,j}(s),\qquad
u_{b,j}(0)\ne0,\qquad \sum_je_{b,j}=n.
\]

Lift every coefficient to R, retaining all zero coefficients below \(e_{b,j}\) as zero. This gives

\[
\mathcal A_b=\prod_j R[[S_{b,j}]],\qquad
T_b\longmapsto \widetilde F_{b,j}(S_{b,j})
=S_{b,j}^{e_{b,j}}U_{b,j}(S_{b,j}),
\quad U_{b,j}(0)\in R^\times. \tag{10.1}
\]

Each factor is finite free of rank \(e_{b,j}\) over \(R[[T_b]]\). A direct division proof is useful. If \(F(S)=S^eU(S)\), then every \(H(S)\) has a unique expression

\[
H(S)=P_0(S)+F(S)H_1(S),\qquad \deg P_0<e.
\]

Iterate this decomposition. F-adic and \(S^e\)-adic completeness agree, giving
\[
H(S)=\sum_{i=0}^{e-1}h_i(F(S))S^i,\qquad h_i(T)\in R[[T]].
\]
Reducing successively modulo powers of F proves uniqueness. Thus \(1,S,\ldots,S^{e-1}\) is a free basis. No Weierstrass theorem is needed here.

On the boundary ring, the p-adic completion of \(R[[T_b]][T_b^{-1}]\), the algebra (10.1) is étale. Its reduction is the given étale generic algebra over \(k((t_b))\); a finite flat algebra with étale reduction over this complete ring is étale, for instance by the vanishing of relative differentials and Nakayama.

This construction lifts an ordinary finite map of discs. It makes no claim to lift the action of a wild Galois group. The distinction is essential.

### 10.2. Lift every cover over one fixed base curve

Use SGA 1, III.7.3–7.4 to choose a single smooth projective R-curve \(\mathcal E\) with special fibre E. Lift each specified parameter \(t_b\) to \(T_b\) in the completed local ring. Smoothness identifies that completed ring with \(R[[T_b]]\), with the prescribed reduction.

For each cover \(C\to E\) counted, choose isomorphisms of its completed algebras with the specified \(A_b\). Saïdi's non-Galois local–global Proposition 1.6 applies to \(\mathcal E\), those special-fibre covers, and the fixed compatible local lifts \(\mathcal A_b\). It supplies a finite cover

\[
\mathcal C\longrightarrow\mathcal E \tag{10.2}
\]

with special fibre \(C\to E\), those completed local algebras, and an étale formal restriction away from B.

This cover is finite locally free of rank n. Near the special fibre this is checked by the explicit local bases at B and by étaleness elsewhere. The nonflat locus has closed image in the proper R-scheme \(\mathcal E\); that image misses the special fibre, hence is empty. The same properness argument applied to the nonsmooth locus shows that \(\mathcal C\) is smooth over R. Its completed special-fibre neighborhoods are smooth formal R-discs, and away from B the lifted cover is étale over the smooth base. It is projective, being finite over \(\mathcal E\).

The generic base curve \(\mathcal E_{\overline K}\) is geometrically connected and has genus h. For connectedness, after any finite extension of the DVR the total base remains regular and flat; its irreducible components are disjoint, all dominate the DVR, and all meet the special fibre by properness. The connected special fibre therefore forces a single component. Genus h follows from constancy of \(\chi(\mathcal O)\). No connectedness assumption on \(\mathcal C\) is used.

When \(B=\varnothing\), the same step is just lifting the finite étale cover through the infinitesimal thickenings and algebraizing. It is also the empty-local-data instance of the patching construction.

### 10.3. All generic covers have the same discriminant divisor

The determinant of the trace pairing of the finite locally free algebra (10.2) defines an effective discriminant divisor \(\Delta_C\) on \(\mathcal E\). At b its completed ideal is exactly the discriminant ideal of the fixed algebra \(\mathcal A_b\); modulo p this becomes \((t_b^{d_b})\), up to a unit. At all other special-fibre points it is a unit.

In particular, its equation is a nonzerodivisor on the regular surface \(\mathcal E\) and has no vertical component. The divisor is flat over R: at a special-fibre point, the reduction of its equation is a nonzerodivisor in the smooth one-dimensional local ring of E, so p remains a nonzerodivisor on the quotient. It is proper with zero-dimensional fibres, hence finite. Thus it is finite flat of degree

\[
\operatorname{length}_k(\Delta_{C,k})
=\sum_bd_b=D. \tag{10.3}
\]

Moreover \(\Delta_C\) is independent of C. For two lifts, their discriminant ideals agree after completion at every special-fibre point, since their prescribed local lifted algebras agree. Faithful flatness of local completion gives equality of the ideal stalks there. If I and J are the two coherent ideals, the supports of \((I+J)/I\) and \((I+J)/J\) consequently miss the special fibre. A nonempty closed subset of a proper R-scheme meets that fibre, so both quotients vanish. Hence I=J.

If at least one cover exists, denote the common divisor by \(\Delta\). Over \(\overline K\), write it as

\[
\Delta_{\overline K}=\sum_{i=1}^{s}d_i z_i,\qquad
\sum_id_i=D. \tag{10.4}
\]

All lifted generic covers are branched in this one fixed support with exactly these discriminant exponents. Simple branching is neither assumed nor required.

### 10.4. Distinct special covers stay distinct geometrically generically

Choose one lift (10.2) for each special cover. Suppose two chosen generic covers become isomorphic over \(\overline K\). The isomorphism is defined over some finite extension \(K'/K\). Its valuation ring \(R'\) is a finite complete DVR over R with residue k.

The base-changed total sources are smooth over \(R'\), hence normal, and finite over the regular integral base \(\mathcal E_{R'}\). Each is the normalization of that base in the finite product of its generic function fields. Indeed, on an affine chart, a finite normal algebra with all components dominant is the integral closure in that product: any element integral over the base is integral over this algebra and hence lies in it. The generic isomorphism identifies the products and therefore extends uniquely to the normalizations. Reducing modulo the maximal ideal gives an E-isomorphism of the two special covers.

This proves an injection of special-cover classes into the classes of characteristic-zero covers of the fixed generic curve with the fixed divisor (10.4). The use of a product of fields is exactly what permits disconnected sources.

### 10.5. The characteristic-zero permutation count

For a complex smooth projective genus-h curve punctured at the s points \(z_i\), covering-space monodromy and Riemann existence describe a degree-n cover by a tuple

\[
(\alpha_1,\beta_1,\ldots,\alpha_h,\beta_h,
\sigma_1,\ldots,\sigma_s)\in S_n^{2h+s}
\]

with the usual product relation, modulo simultaneous conjugation. Transitivity corresponds to connectedness; we do not impose it.

The local discriminant exponent in characteristic zero is

\[
d_i=\operatorname{ind}(\sigma_i)
=n-\#\{\text{cycles of }\sigma_i\}.
\]

A permutation of index d is a product of exactly d transpositions: a cycle of length e is a product of \(e-1\) transpositions, and disjoint cycles give the sum. Therefore

\[
\#\{\sigma\in S_n:\operatorname{ind}(\sigma)=d\}
\le \binom n2^{\,d}\le n^{2d} \tag{10.5}
\]

for \(n\ge2\), with the index-zero case giving just the identity. There are at most \((n!)^{2h}\) choices of the handle generators. Ignoring the product relation and simultaneous conjugation only increases the number. Multiplying (10.5) gives

\[
N\le(n!)^{2h}\prod_i n^{2d_i}
=(n!)^{2h}n^{2D}. \tag{10.6}
\]

The same estimate holds over every algebraically closed field of characteristic zero, without assuming that field embeds in \(\mathbf C\). If it failed, choose finitely many distinct covers exceeding the integer on the right. Their base curve, maps, fixed discriminant support and multiplicities, and finite local-algebra conditions needed for those maps descend to a finitely generated characteristic-zero field F. Embed F into \(\mathbf C\). Distinctness is preserved: an isomorphism over \(\mathbf C\) would make the finite-type Isom scheme over F nonempty, hence give a point over an algebraic closure of F and then over the original algebraically closed field. This contradicts the complex bound. Equivalently, one only needs to descend the finite collection of covers and the common discriminant divisor; their full formal coefficient series need not be descended.

Applying this to (10.4), and using the injection in Section 10.4, proves (10.6) in positive characteristic too. If the original k already has characteristic zero, Section 10.5 applies directly.

### 10.6. Boundary cases and the stated asymptotic

For \(n=1\), a finite generically étale degree-one map of smooth projective curves is an isomorphism, and every prescribed rank-one local algebra is the base DVR. Thus there is exactly one class and the value is one. A disconnected degree-one source cannot have more than one positive-degree component.

If \(B=\varnothing\) or all \(d_b=0\), the proof gives the unramified bound \((n!)^{2h}\). When also \(h=0\), a disconnected étale cover is the disjoint union of n copies of the identity; its class is unique, consistent with the value one. Connected covers of degree greater than one are then absent.

Finally, if \(D\le cn\), then \(n!\le n^n\) gives

\[
(n!)^{2h}n^{2D}\le n^{(2h+2c)n}.
\]

This proves the claimed \(n^{O_{h,c}(n)}\) growth with an explicit exponent.

## 11. Adversarial checks, necessary distinctions, and limitations of the proof

The main statements survive the following checks.

* **Coefficient field versus geometry.** No X, local model, line bundle, or parameter coefficient is required to descend to a finite field. Bézout counts geometric components over arbitrary algebraically closed k; q only enters through the Frobenius period and the finite coefficient algebra.
* **Large local groups.** The trace-dual estimate depends on \(\lceil\delta/e\rceil\), not on e or \(|I|\). The splitting cover used for purity can be arbitrarily large, since it is never counted.
* **Wild field-character order.** The coefficient cover is used with the shorter period \(a=f/m\); a period-f count on that cover would lose a factor m and would not prove the stated theorem. Equations (8.2)–(8.5) account for its wild different.
* **Projective obstruction.** Vanishing is used only on the affine U and with the correct twisted coefficient module in the semilinear extension. The empty-P case is handled separately, so no false assertion about lifting every projective representation of a proper curve is made.
* **Complete local information.** The local jet equations encode isomorphism with one complete model, including the closing semilinear arrow. They do not replace this by the image group, conductor, or ramification filtration.
* **Local lifting in the cover theorem.** Only ordinary maps of formal discs are lifted. No lifting of a wild group action or of a prescribed Galois group is required.
* **Disconnected covers.** The normalization argument uses products of fields, and the characteristic-zero count permits arbitrary permutation actions. Neither place silently imposes transitivity.
* **Small ranks.** For r=1, the determinant argument is used directly. In the projective-semilinear statement \(\mathrm{PGL}_1=1\), so fixing \(\chi\) leaves exactly one possible global homomorphism if its local data agree.
* **Empty fibres and incompatible local choices.** All constructions are upper bounds for nonempty fibres. A fixed determinant equation or a local jet scheme may have no solutions; this only decreases the count.

The full-local-type hypothesis cannot simply be replaced by a bound on normalized differents. For example, on \(\mathbf A^1_k\) the Artin–Schreier covers

\[
y^p-y=cx,\qquad c\in k^\times,
\]

have one point above infinity, break one, and normalized different \(2(p-1)/p\). Distinct values of c modulo the finite scalar action of \(\mathbf F_p^\times\) give infinitely many covers over the fixed x-line: a degree-one-pole Artin–Schreier class cannot be removed by \(h^p-h\). Embedding \(\mathbf Z/p\) in the upper-unipotent subgroup of \(\mathrm{GL}_2(\mathbf F_p)\) similarly gives infinitely many linear classes up to the finite scalar conjugacies. Their complete local homomorphisms vary. The same family has constant degree p and discriminant \(2(p-1)\), so a discriminant bound alone cannot replace the prescribed completed algebras in the third theorem.

No numerical experiment, proof assistant, or computer algebra verification was used to establish the reconstruction. The affine parameter spaces are existence constructions, not an implemented enumeration algorithm. All constants are deliberately loose. The substantive validity rests on the written local contraction, component-constancy, and coefficient-cover equivalence arguments, which are supplied in full for later comparison.

## 12. References

Esnault, H., Shusterman, M., & Srinivas, V. (n.d.). *Finite presentation of the tame fundamental group* [Author-hosted preprint]. https://page.mi.fu-berlin.de/esnault/preprints/helene/141_ess.pdf

Grothendieck, A. (Ed.). (1971/2003). *Revêtements étales et groupe fondamental (SGA 1)* (Séminaire de géométrie algébrique du Bois Marie, 1960–1961; retypeset edition, Documents Mathématiques 3). Société Mathématique de France. https://arxiv.org/abs/math/0206203

Hashemi, A., Heintz, J., Pardo, L. M., & Solernó, P. (2017). *On Bézout inequalities for non-homogeneous polynomial ideals* [Preprint, arXiv:1701.04341; exploratory exposure, not used as a theorem source]. https://arxiv.org/abs/1701.04341

Heintz, J. (1983). Definability and fast quantifier elimination in algebraically closed fields. *Theoretical Computer Science, 24*(3), 239–277. https://doi.org/10.1016/0304-3975(83)90002-6

Kumar, M., & Parameswaran, A. J. (2015). *Formal orbifolds and orbifold bundles in positive characteristic* [Preprint, arXiv:1512.03235v1]. https://arxiv.org/abs/1512.03235

Milne, J. S. (2013). *Lectures on étale cohomology* (Version 2.21). https://www.jmilne.org/math/CourseNotes/LEC.pdf

Mumford, D. (1970). *Abelian varieties*. Oxford University Press. Original-text scan consulted at https://djvu.online/file/2tC7xp3dbqGCh

Saïdi, M. (2004). Wild ramification and a vanishing cycles formula. *Journal of Algebra, 273*, 108–128. https://doi.org/10.1016/S0021-8693(03)00288-6

The Stacks Project Authors. (2026). *The Stacks Project*. Tags 0BS6, 0BW0, 0C1B, 0BMB, 03SC, 0BUA, 0BF9, and 0B9T, as individually linked in the import table. https://stacks.math.columbia.edu

The following exposure appendices form part of this frozen document. They list encountered sources whether or not they were useful. Incidental or unverified search results are not silently promoted to mathematical authorities.


## Appendix A. Direct web-exposure inventory

### A0. Initial search, retained source-reference inventory

The initial search response was not cached in the orchestration store before context compaction. Its queries and the following exposed reference IDs were retained in the working record. Exact web-tool reference IDs are supplied as locators; where a full URL was not retained, only the retained domain/topic is given, explicitly rather than an invented URL. This is a metadata-retention limitation. None of these sources was opened in that initial call or used as a proof authority. The queries were:

1. finite field representations fundamental group curve fixed local monodromy number bounded wild ramification
2. number finite etale covers curve prescribed local extensions characteristic p bound genus different

All entries below were search-returned snippets/text.

| Exact source reference | Retained locator or topic |
|---|---|
| turn907838948academia22 | https://arxiv.org/abs/2606.31341 — finiteness of geometric representations |
| turn907838948search0 | openmaths.org, Lefschetz and finite étale covers |
| turn907838948search1 | researchgate.net/publication/408302688, same finiteness paper |
| turn907838948search23 | https://par.nsf.gov/servlets/purl/10225484 — arithmetic representations II |
| turn907838948search2 | paperity.org, item 373732347, same finiteness paper |
| turn907838948search24 | imi.kyushu-u.ac.jp, PDF ending mil_87.pdf |
| turn907838948search3 | sciencedirect.com, PII S1071579726000687, minimum genus |
| turn907838948search4 | openmaths.org, weights and purity |
| turn907838948search5 | kokunoyumeto.github.io, course AG-DFG-05 |
| turn907838948search25 | https://www.math.u-bordeaux.fr/~acadoret/Finiteness.pdf |
| turn907838948search6 | openmaths.org, étale fundamental groups |
| turn907838948search7 | n-yamaguchi, NYLL proper-cover growth |
| turn907838948search8 | bnaskrecki, fifteen covers |
| turn907838948search9 | wcook04, Etale-covers-with-a-prescribed-exterior-sheet-September-24-2026.html |
| turn907838948search26 | Harvard ctm, fermat.pdf |
| turn907838948search10 | openmaths.org, proper fundamental groups |
| turn907838948search27 | https://ulam.ai/research/litt-3.pdf |
| turn907838948search11 | valency counterexamples |
| turn907838948academia28 | https://arxiv.org/abs/1809.03524 |
| turn907838948academia29 | https://arxiv.org/abs/2008.09060 |
| turn907838948search12 | openmaths.org, torsion sheaves |
| turn907838948search13 | MathOverflow question 868 |
| turn907838948search30 | hexagonmath, 2612.00014v3 |
| turn907838948search14 | alphabetamath.cc, genus relation |
| turn907838948search15 | openmaths.org, AG-DFG-05 |
| turn907838948academia32 | https://arxiv.org/abs/1811.04192 — balanced presentations |
| turn907838948search16 | Wiley, blms70361 |
| turn907838948search17 | researchgate.net/publication/343786398 |
| turn907838948search18 | kokunoyumeto.github.io, Weil–Deligne material |
| turn907838948search19 | researchgate.net/publication/364732777 |
| turn907838948search20 | Springer, DOI suffix 40574-024-00427-6 |
| turn907838948search21 | openmaths.org, local ramification |
| turn907838948youtube34 | YouTube, Montanucci lecture metadata |
| turn907838948youtube35 | YouTube, Gaitsgory lecture metadata |
| turn907838948search36 | Wikipedia, complete curve |
| turn907838948search37 | Wikipedia, étale cohomology |
| turn907838948search38 | Wikipedia, elliptic curve |
| turn907838948search39 | Wikipedia, étale fundamental group |
| turn907838948search40 | Wikipedia, Nisnevich topology |

This inventory enumerates every source block in the retained web-tool responses, including irrelevant snippets, secondary mirrors, search-returned long extracts, unsuccessful opens, and incidental neighboring text from finds. A source's presence here does not imply reliance. The only imported mathematical results are identified in Section 1; nearby exploratory reliance is disclosed in Section 0. No result from an unverified exposition, generated review, forum, encyclopedia, or software formalization index is used as an authority. Cached re-reads of the same returned text did not create additional web exposures.

The cached response identifiers below group calls for auditability; they are not a claim about chronological ordering. Query text is not part of the stored response payload, and unretained query strings are not reconstructed from memory. The original tool-call transcript retains them. Exact source reference IDs, returned URLs, operation descriptors where present, and displayed extraction line ranges are retained below.

### p22_search2

- turn166562722search0 — https://aif.centre-mersenne.org/articles/10.5802/aif.1069/; search-returned text/snippets; title: Local-to-global extensions of representations of fundamental groups.
- turn166562722search1 — https://www.academia.edu/55940474/Local_to_global_extensions_of_representations_of_fundamental_groups; search-returned text/snippets; title: Local-to-global extensions of representations of fundamental groups.
- turn166562722search7 — https://arxiv.org/pdf/1903.00726#page=39; search-returned text/snippets; title: # A. On local-to-global extensions of finite local torsors.
- turn166562722search8 — https://aif.centre-mersenne.org/item/10.5802/aif.1069.pdf#page=25; search-returned text/snippets; title: Local-to-global extensions of representations of fundamental groups.
- turn166562722search2 — https://www.numdam.org/articles/10.5802/aif.1069/; search-returned text/snippets; title: Local-to-global extensions of representations of fundamental groups.
- turn166562722search3 — https://www.numdam.org/item/AIF_1986__36_4_69_0/; search-returned text/snippets; title: Local-to-global extensions of representations of fundamental groups.
- turn166562722search4 — https://www.numdam.org/item/ASENS_2011_4_44_4_537_0/; search-returned text/snippets; title: The local lifting problem for actions of finite groups on curves.
- turn166562722search5 — https://grothendiecksga.com/read/sga7/fr/2.html; search-returned text/snippets; title: PROPRIÉTÉS DE FINITUDE DU GROUPE FONDAMENTAL — SGA 7.
- turn166562722search6 — https://www.numdam.org/articles/10.5802/jtnb.1000/; search-returned text/snippets; title: Fundamental groups and good reduction criteria for curves over positive characteristic local fields.

### p22_search3

- turn985680324search35 — https://doi.org/10.17323/1609-4514-2017-17-4-635-666#page=18; search-returned text/snippets; title: ### 3.1. Orbifold fundamental group..
- turn985680324search36 — https://citeseerx.ist.psu.edu/document?doi=3fd36236b710189e5e9a94aa089eee92319f8176&repid=rep1&type=pdf#page=17; search-returned text/snippets; title: SURFACES OF GENERAL TYPE WITH pg = q = 1, K2 = 8 AND BICANONICAL.
- turn985680324search0 — https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70547; search-returned text/snippets; title: The fundamental group of the complement of a generic fiber-type curve.
- turn985680324search1 — https://link.springer.com/article/10.1007/s13398-026-01853-1; search-returned text/snippets; title: On the topology of fiber-type curves: an affine Zariski pair of nodal curves.
- turn985680324search37 — https://zaguan.unizar.es/record/170400/files/texto_completo.pdf#page=6; search-returned text/snippets; title: On the topology of fiber-type curves: an affine Zariski pair of nodal curves.
- turn985680324search38 — https://www2.math.upenn.edu/~harbater/v6Baall.pdf#page=1; search-returned text/snippets; title: # Embedding Problems with Local Conditions.
- turn985680324search39 — https://webspace.maths.qmul.ac.uk/b.noohi/papers/Uniformization.pdf#page=12; search-returned text/snippets; title: UNIFORMIZATION OF DELIGNE-MUMFORD CURVES.
- turn985680324search40 — https://math.mcmaster.ca/~boden/preprints/hub1.pdf#page=5; search-returned text/snippets; title: <visual_element id="e1">.
- turn985680324search2 — https://link.springer.com/article/10.1007/s10711-020-00554-2; search-returned text/snippets; title: Isotopic tiling theory for hyperbolic surfaces.
- turn985680324search3 — https://link.springer.com/article/10.1007/s13373-015-0070-1; search-returned text/snippets; title: Topological methods in moduli theory.
- turn985680324search4 — https://www.academia.edu/179920935/The_fundamental_group_of_a_quotient_of_a_product_of_curves; search-returned text/snippets; title: The fundamental group of a quotient of a product of curves.
- turn985680324search5 — https://doi.org/10.1007/s13163-024-00504-6; search-returned text/snippets; title: Distinguishing 2-knots admitting circle actions by fundamental groups.
- turn985680324search6 — https://www.academia.edu/671180/Quotients_of_products_of_curves_new_surfaces_with_p_g_0_and_their_fundamental_groups; search-returned text/snippets; title: Quotients of products of curves, new surfaces with $ p_g= 0$ and their fundamental groups.
- turn985680324search7 — https://www.academia.edu/25036297/The_fundamental_group_and_torsion_group_of_Beauville_surfaces; search-returned text/snippets; title: The fundamental group and torsion group of Beauville surfaces.
- turn985680324search8 — https://www.academia.edu/72461757/Enumerative_geometry_of_the_curves_defined_by_y_d_f_x_; search-returned text/snippets; title: Enumerative geometry of the curves defined by y^{d}=f(x).
- turn985680324search9 — https://studylib.net/doc/11110062/uniformization-of-deligne-mumford-curves; search-returned text/snippets; title: UNIFORMIZATION OF DELIGNE-MUMFORD CURVES.
- turn985680324search10 — https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/tlm3.12043; search-returned text/snippets; title: Counting curves on orbifolds.
- turn985680324search11 — https://www.academia.edu/78396958/Cyclic_Symmetry_on_Complex_Tori_and_Bagnera_De_Franchis_Manifolds; search-returned text/snippets; title: Cyclic Symmetry on Complex Tori and Bagnera–De Franchis Manifolds.
- turn985680324search12 — https://doi.org/10.4213/im9357e; search-returned text/snippets; title: Vik. S. Kulikov, “On the local fundamental group of the complement of a curve in a normal surface”, Izv. Math., 87:3 (2023), 562–585.
- turn985680324search41 — https://en.wikipedia.org/wiki/Seifert_fiber_space; search-returned text/snippets; title: Seifert fiber space.
- turn985680324academia42 — https://arxiv.org/abs/1604.05531; search-returned text/snippets; title: Ramification theory and formal orbifolds in arbitrary dimension.
- turn985680324search13 — https://studylib.net/doc/10650497/galois-covers-of-p-over-q-with-prescribed-local-or; search-returned text/snippets; title: Galois covers of P over Q with prescribed local or.
- turn985680324search43 — https://en.wikipedia.org/wiki/Orbifold; search-returned text/snippets; title: Orbifold.
- turn985680324search14 — https://www.researchgate.net/publication/2394813_Topics_in_Galois_Theory; search-returned text/snippets; title: Topics in Galois Theory.
- turn985680324search15 — https://doi.org/10.1016/j.indag.2014.07.004; search-returned text/snippets; title: Poisson varieties from Riemann surfaces.
- turn985680324academia44 — https://arxiv.org/abs/1512.03235; search-returned text/snippets; title: Formal orbifolds and orbifold bundles in positive characteristic.
- turn985680324search16 — https://jtnb.centre-mersenne.org/item/JTNB_2005__17_1_271_0/; search-returned text/snippets; title: Galois covers of $\mathbb{P}^1$ over $\mathbb{Q}$ with prescribed local or global behavior by specialization.
- turn985680324search17 — https://www.academia.edu/11415336/On_fundamental_groups_related_to_degeneratable_surfaces_conjectures_and_examples; search-returned text/snippets; title: On fundamental groups related to degeneratable surfaces: conjectures and examples.
- turn985680324search18 — https://alphabetamath.cc/representation-theory/haar-measure-existence-and-uniqueness; search-returned text/snippets; title: Haar Measure Existence and Uniqueness — Alphabeta Math.
- turn985680324search19 — https://www.academia.edu/97183451/The_local_lifting_problem_for_actions_of_finite_groups_on_curves; search-returned text/snippets; title: The local lifting problem for actions of finite groups on curves.
- turn985680324search20 — https://www.academia.edu/52295316/Some_plane_curves_whose_complements_have_non_abelian_fundamental_groups; search-returned text/snippets; title: Some plane curves whose complements have non-abelian fundamental groups.
- turn985680324search21 — https://www.clinicalbiostats.com/tutorials/undergraduate-mathematics-real-analysis/the-covering-strategy/; search-returned text/snippets; title: The Covering Strategy — Clinical Biostats.
- turn985680324search22 — https://doi.org/10.1016/j.top.2004.01.006; search-returned text/snippets; title: Fundamental groups of complements of plane curves and symplectic invariants.
- turn985680324search23 — https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/blms.70455; search-returned text/snippets; title: Totally elliptic surface group representations.
- turn985680324search24 — https://numdam.org/articles/10.5802/jtnb.490/; search-returned text/snippets; title: Galois covers of $\mathbb{P}^1$ over $\mathbb{Q}$ with prescribed local or global behavior by specialization.
- turn985680324search25 — https://www.academia.edu/78396929/Surface_classification_and_local_and_global_fundamentals_groups_I; search-returned text/snippets; title: Surface classification and local and global fundamentals groups, I.
- turn985680324search26 — https://doczz.net/doc/4315023/i.-topological-background---university-of-california--riv...; search-returned text/snippets; title: I. Topological background - University of California, Riverside - australia and new zealand.
- turn985680324search27 — https://www.researchgate.net/publication/286512933_Formal_orbifolds_and_orbifold_bundles_in_positive_characteristic; search-returned text/snippets; title: Formal orbifolds and orbifold bundles in positive characteristic.
- turn985680324youtube46 — https://www.youtube.com/watch?v=hvMDOhylhAQ; search-returned text/snippets; title: Cécile Gachet: Orbifold fundamental groups of log Calabi-Yau surface pairs, and the Jordan constant - YouTube.
- turn985680324academia47 — https://arxiv.org/abs/2507.10508; search-returned text/snippets; title: Geometric realizability of epimorphisms to curve orbifold groups.

### p22_search4

- turn633740383search0 — https://portal.mardi4nfdi.de/wiki/Number_of_two-dimensional_irreducible_representations_of_the_fundamental_group_of_a_curve_over_a_finite_field; search-returned text/snippets; title: Number of two-dimensional irreducible representations of the fundamental group of a curve over a finite field - MaRDI portal.
- turn633740383search1 — https://cris.ariel.ac.il/en/publications/counting-local-systems-via-the-trace-formula-5/; search-returned text/snippets; title: Counting local systems via the trace formula.
- turn633740383search2 — https://avesis.marmara.edu.tr/yayin/74b4bb94-d2f3-4790-b96f-1c5e93113d10/local-systems-with-tame-and-a-unipotent-local-monodromy; search-returned text/snippets; title: Local systems with tame, and a unipotent, local monodromy.
- turn633740383academia6 — https://arxiv.org/abs/2210.13563; search-returned text/snippets; title: Boundedness of trace fields of rank two local systems.
- turn633740383search7 — https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E84D7B7E39DF9EDC518B5E7972607C9B/S2050509421000712a.pdf/div-class-title-span-class-italic-p-span-adic-estimates-of-abelian-artin-span-class-italic-l-span-functions-on-curves-div.pdf#page=1; search-returned text/snippets; title: # \(p\)-adic estimates of abelian Artin \(L\)-functions on curves.
- turn633740383search3 — https://www.sciencedirect.com/science/article/pii/S0022314X26000181; search-returned text/snippets; title: Comparison of component groups of ℓ-adic and mod ℓ monodromy groups.
- turn633740383search8 — https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=52; search-returned text/snippets; title: CHAPTER 7 Local Monodromy at Zero of a Convolutio.
- turn633740383search4 — https://doi.org/10.1016/J.FFA.2014.12.002; search-returned text/snippets; title: A note on some Picard curves over finite fields.
- turn633740383search5 — https://www.researchgate.net/publication/356375496_The_Picard_Group_of_Vertex_Affinoids_in_the_First_Drinfeld_Covering; search-returned text/snippets; title: The Picard Group of Vertex Affinoids in the First Drinfeld Covering.
- turn633740383search9 — https://webusers.imj-prg.fr/~laurent.fargues/cdcBC2.pdf#page=6; search-returned text/snippets; title: TRYING TO UNDERSTAND LOCAL CLASS FIELD THEORY.

### p22_search5

- turn986254054search11 — https://page.mi.fu-berlin.de/esnault/preprints/helene/141_ess.pdf#page=2; search-returned text/snippets; title: 2 HÉLÈNE ESNAULT, MARK SHUSTERMAN, AND VASUDEVAN SRINIVAS.
- turn986254054search0 — https://www.academia.edu/93104709/ON_%CE%B9_ADIC_ITERATED_INTEGRALS_IV_Ramification_and_generators_of_Galois_actions_on_fundamental_groups_and_torsors_of_paths; search-returned text/snippets; title: ON ι-ADIC ITERATED INTEGRALS, IV -Ramification and generators of Galois actions on fundamental groups and torsors of paths.
- turn986254054search1 — https://link.springer.com/article/10.1007/s00222-017-0733-5; search-returned text/snippets; title: Wild ramification and $$K(\pi , 1)$$ spaces.
- turn986254054search12 — https://citeseerx.ist.psu.edu/document?doi=ac4f8077eaba305cbc7b2e829e25bb6fbd1b7652&repid=rep1&type=pdf#page=33; search-returned text/snippets; title: THE q-ANALOGUE OF THE WILD FUNDAMENTAL.
- turn986254054search2 — https://www.scribd.com/document/806533070/Gru-End-Ken-Thesis; search-returned text/snippets; title: Gru End Ken Thesis | PDF | Field (Mathematics) | Thesis.
- turn986254054search3 — https://studylib.net/doc/13185909/abhyankar%E2%80%99s-conjectures-in-galois-theory--current-status-...; search-returned text/snippets; title: ABHYANKAR’S CONJECTURES IN GALOIS THEORY: CURRENT STATUS AND FUTURE DIRECTIONS.
- turn986254054search4 — https://www.scribd.com/document/1031608095/Pete-L-Clark-Algebraic-Number-Theory-II; search-returned text/snippets; title: Pete L. Clark - Algebraic Number Theory II | PDF | Field (Mathematics) | Ring (Mathematics).
- turn986254054search5 — https://jcreinhold.github.io/sga/i/10-specialization-of-the-fundamental-group.html; search-returned text/snippets; title: SGA 1, Exposé X — Theory of Specialization of the Fundamental Group | English Translation.
- turn986254054search6 — https://seminari.dm.unibo.it/mat/serials/27; search-returned text/snippets; title: Seminari del Dipartimento di Matematica.
- turn986254054search7 — https://www.math.tau.ac.il/~haran/FA_Workshop2010/abstracts.html; search-returned text/snippets; title: Field Arithmetic in Tel-Aviv.
- turn986254054search8 — https://paperity.org/p/374801541/generators-for-automorphisms-of-special-groups; search-returned text/snippets; title: Generators for automorphisms of special groups (pdf) | Paperity.
- turn986254054search9 — https://hexagonmath.org/search?cursor=eyJ2IjoxLCJzb3J0RGF0ZSI6IjIwMjYtMTEtMjlUMDU6MTM6MTMuMDgwWiIsImlkZW50aWZpZXIiOiIyNjExLjAxMjg1In0&direction=next&page=2&per_page=50; search-returned text/snippets; title: All works · Hexagon.
- turn986254054search10 — https://scirate.com/?date=2026-05-21&page=44&range=31; search-returned text/snippets; title: Top arXiv papers.

### p22_search6

- turn877139552search0 — https://www.researchgate.net/publication/370437652_An_obstruction_to_lifting_to_characteristic_0; search-returned text/snippets; title: An obstruction to lifting to characteristic 0.
- turn877139552search1 — https://www.researchgate.net/publication/376750036_Local_systems_with_quasi-unipotent_monodromy_at_infinity_are_dense?_tp=eyJjb250ZXh0Ijp7InBhZ2UiOiJzY2llbnRpZmljQ29udHJpYnV0aW9ucyIsInByZXZpb3VzUGFnZSI6bnVsbCwic3ViUGFnZSI6bnVsbH19; search-returned text/snippets; title: Local systems with quasi-unipotent monodromy at infinity are dense.
- turn877139552search2 — https://dokumen.pub/whats-next-the-mathematical-legacy-of-william-p-thurston-ams-205-9780691185897.html; search-returned text/snippets; title: What's Next?: The Mathematical Legacy of William P. Thurston (AMS-205) 9780691185897 - DOKUMEN.PUB.
- turn877139552search3 — https://frangarciaco.github.io/comp_aspects.html; search-returned text/snippets; title: Francisco Garcia Cortes | Some remarks.
- turn877139552search4 — https://www.researchgate.net/publication/400812061_Pro-Algebraic_Site; search-returned text/snippets; title: Pro-Algebraic Site.
- turn877139552search5 — https://scirate.com/search?q=au%3AHai_P+in%3Amath; search-returned text/snippets; title: au:Hai_P in:math - SciRate Search.
- turn877139552search6 — https://trough.jackmccarthy.org/coverage/index.html; search-returned text/snippets; title: Coverage - Trough.
- turn877139552search7 — https://onlinelibrary.wiley.com/doi/10.1002/mana.70049?af=R; search-returned text/snippets; title: On the section conjecture over fields of finite type.
- turn877139552search8 — https://github.com/sebastienpalcoux/sharp-intermediate-subgroup-bounds/blob/main/manuscript/sharp_intermediate_subgroup_bounds_certified.tex; search-returned text/snippets; title: sharp-intermediate-subgroup-bounds/manuscript/sharp_intermediate_subgroup_bounds_certified.tex at main · sebastienpalcoux/sharp-intermediate-subgroup-bounds · GitHub.
- turn877139552search9 — https://www.sciencedirect.com/science/article/abs/pii/S0001870823004899; search-returned text/snippets; title: Cellular A1-homology and the motivic version of Matsumoto's theorem.
- turn877139552search10 — https://onlinelibrary.wiley.com/doi/full/10.1002/mana.70049; search-returned text/snippets; title: On the section conjecture over fields of finite type.
- turn877139552search11 — https://www.researchgate.net/publication/293169669_Rational_Points_and_Arithmetic_of_Fundamental_Groups_Evidence_for_the_Section_Conjecture_Preface; search-returned text/snippets; title: Rational Points and Arithmetic of Fundamental Groups Evidence for the Section Conjecture Preface.
- turn877139552search12 — https://www.academia.edu/164845607/Virtual_homology_of_residually_free_groups_and_profinite_rigidity_of_direct_products; search-returned text/snippets; title: Virtual homology of residually free groups and profinite rigidity of direct products.
- turn877139552search13 — https://www.researchgate.net/publication/352015677_On_the_Universal_Extensions_in_Tannakian_Categories; search-returned text/snippets; title: On the Universal Extensions in Tannakian Categories.
- turn877139552search14 — https://kokunoyumeto.github.io/open-math-courses-public/; search-returned text/snippets; title: Open Mathematics Courses.
- turn877139552search15 — https://www.researchgate.net/publication/359197839_Density_of_Arithmetic_Representations_of_Function_Fields; search-returned text/snippets; title: Density of Arithmetic Representations of Function Fields.
- turn877139552search16 — https://math.uchicago.edu/seminars/geometric_langlands.html; search-returned text/snippets; title: (https://math.uchicago.edu/seminars/geometric_langlands.html).
- turn877139552search17 — https://www.scribd.com/document/962855498/Springer-Algebra-9-Finite-Groups-of-Lie-Type-Finite-Dimensional-Division-Algebras-A-I-Kostrikin-and-I-R-Shafarevich; search-returned text/snippets; title: Algebra IX: Finite Groups of Lie Type | PDF | Group (Mathematics) | Topology.
- turn877139552search36 — https://uva.theopenscholar.com/files/ixqrlw/files/csp_text_5.pdf#page=4; search-returned text/snippets; title: Prasad’s work on the congruence subgroup problem.
- turn877139552search18 — https://www.webkkk.net/TauCetiProject/TauCetiRoadmap/blob/main/TauCetiRoadmap/EndoscopicTransferAndUnitaryTraceComparison/README.md; search-returned text/snippets; title: TauCetiRoadmap/TauCetiRoadmap/EndoscopicTransferAndUnitaryTraceComparison/README.md at main · TauCetiProject/TauCetiRoadmap · GitHub.
- turn877139552search19 — https://scirate.com/?date=2026-07-05&page=185&range=31; search-returned text/snippets; title: Top arXiv papers.
- turn877139552search20 — https://scirate.com/?date=2026-11-11&page=162&range=56; search-returned text/snippets; title: Top arXiv papers.
- turn877139552search21 — https://openmaths.org/courses/; search-returned text/snippets; title: Open Mathematics Courses.
- turn877139552search22 — https://openurl.ebsco.com/results?bquery=DE+%22GROUP+actions+%28Mathematics%29%22&page=1&sid=ebsco%3Aocu_results%3Acache; search-returned text/snippets; title: Search Results | Scholarly Articles, Journals, and E-Books | EBSCOhost.
- turn877139552search23 — https://www.scribd.com/document/448184336/Colliot-Thelene-J-Quadratic-forms-linear-algebraic-groups-and-cohomology-pdf; search-returned text/snippets; title: Quadratic Forms and Cohomology Insights | PDF | Field (Mathematics) | Ring (Mathematics).
- turn877139552search37 — https://www.icts.res.in/sites/default/files/2020-07-30Rapinchuk.pdf#page=4; search-returned text/snippets; title: 4 of positive characteristic. This brings us to t.
- turn877139552search24 — https://sites.google.com/view/ndgttc/home; search-returned text/snippets; title: New Directions in Group Theory and Triangulated Categories.
- turn877139552search25 — https://aimath.robertj1.com/; search-returned text/snippets; title: Open Math Problems Claimed to Be Solved with AI.
- turn877139552search26 — https://dokumen.pub/algebraic-groups-and-number-theory-1-2nbsped-9780521113618-9781139017756.html; search-returned text/snippets; title: Algebraic Groups and Number Theory [1, 2&nbsp;ed.] 9780521113618, 9781139017756 - DOKUMEN.PUB.
- turn877139552search27 — https://www.academia.edu/100276309/Presentations_of_finite_simple_groups_A_quantitative_approach; search-returned text/snippets; title: Presentations of finite simple groups: A quantitative approach.
- turn877139552search28 — https://openmaths.org/courses/LG-GLOB/LG-GLOB-11.html; search-returned text/snippets; title: Modularity lifting: the Taylor–Wiles method in outline · Global Langlands conjectures and functoriality.
- turn877139552search29 — https://scirate.com/?date=2026-10-16&page=114&range=56; search-returned text/snippets; title: Top arXiv papers.
- turn877139552search30 — https://www.academia.edu/8617598/Presentations_of_finite_simple_groups; search-returned text/snippets; title: Presentations of finite simple groups.
- turn877139552search31 — https://borowiecki.dev/list/math.GR/2024-07; search-returned text/snippets; title: Group Theory Jul 2024.
- turn877139552search32 — https://arxiv.cnoctave.top/list/math.GR/2024-07; search-returned text/snippets; title: Group Theory Jul 2024.
- turn877139552search33 — https://www.scribd.com/document/746089794/Faltings-alm-et-extns-astrsq-2002-vol-279; search-returned text/snippets; title: Faltings Alm. Ét. Extns. Astrsq. 2002 Vol. 279 | PDF | Ring (Mathematics) | Mathematical Structures.
- turn877139552search34 — https://isitsolved.com/subjects/algebra; search-returned text/snippets; title: Open problems in algebra and representation theory · Is it solved?.
- turn877139552search35 — https://scirate.com/?date=2026-10-30&page=176&range=7; search-returned text/snippets; title: Top arXiv papers.

### p22_search7

- turn839425343search0 — https://www.themoonlight.io/de/review/a-finiteness-theorem-for-mod-p-galois-representations-over-global-function-fields; search-returned text/snippets; title: [Papierüberprüfung] A finiteness theorem for mod $p$ Galois representations over global function fields.
- turn839425343search1 — https://www.jstage.jst.go.jp/article/tmj/59/1/59_1_67/_article/-char/en; search-returned text/snippets; title: ON THE FINITENESS OF MOD $p$ GALOIS REPRESENTATIONS OF A LOCAL FIELD.
- turn839425343search7 — https://www.kurims.kyoto-u.ac.jp/~kenkyubu/bessatsu/open/B12/pdf/B12_002.pdf#page=2; search-returned text/snippets; title: Smallness of fundamental groups for arithmetic schemes : a resume (Algebraic Number Theory and Related Topics 2007).
- turn839425343search8 — https://arxiv.cnoctave.top/pdf/2607.04340#page=1; search-returned text/snippets; title: On the number of Frobenius periodic vector bundles on elliptic curves.
- turn839425343search9 — https://duepublico2.uni-due.de/servlets/MCRFileNodeServlet/duepublico_derivate_00076024/Paskunas_Tung_2021_Finiteness_properties.pdf#page=2; search-returned text/snippets; title: Finiteness properties of the category of mod p representations of GL2(Qp).
- turn839425343search2 — https://www.sciencedirect.com/science/article/pii/S0022404924000021; search-returned text/snippets; title: An upper bound on the generic degree of the generalized Verschiebung for rank two stable bundles.
- turn839425343search3 — https://doi.org/10.1016/j.aim.2021.107800; search-returned text/snippets; title: The rank two p-curvature conjecture on generic curves.
- turn839425343search4 — https://www.themoonlight.io/en/review/on-the-number-of-frobenius-periodic-vector-bundles-on-elliptic-curves; search-returned text/snippets; title: [Literature Review] On the number of Frobenius periodic vector bundles on elliptic curves.
- turn839425343search5 — https://pith.science/paper/2009.09640; search-returned text/snippets; title: On the mod $p$ cohomology for $\mathrm{GL}_2$: the non-semisimple case.
- turn839425343search6 — https://www.webkkk.net/TauCetiProject/TauCetiRoadmap/blob/main/TauCetiRoadmap/ProetaleCohomologyOfPAdicCurvesAndTowers/README.md; search-returned text/snippets; title: TauCetiRoadmap/TauCetiRoadmap/ProetaleCohomologyOfPAdicCurvesAndTowers/README.md at main · TauCetiProject/TauCetiRoadmap · GitHub.

### p22_search8

- turn791352791academia6 — https://arxiv.org/abs/1512.03235; search-returned text/snippets; title: Formal orbifolds and orbifold bundles in positive characteristic.
- turn791352791search7 — https://data.math.au.dk/publications/phd/2014/math-phd-2014-ss.pdf#page=85; search-returned text/snippets; title: 2. GENERATORS OF THE (ORBIFOLD) FUNDAMENTAL GROUP 85.
- turn791352791search8 — https://www.math.colostate.edu/~renzo/teaching/Orbifolds/Ruan.pdf#page=57; search-returned text/snippets; title: Orbifolds and Stringy Topology.
- turn791352791search0 — https://link.springer.com/article/10.1007/s00222-021-01062-0; search-returned text/snippets; title: The local fundamental group of a Kawamata log terminal singularity is finite.
- turn791352791search1 — https://dokumen.pub/special-metrics-and-group-actions-in-geometry-9783319675183-9783319675190.html; search-returned text/snippets; title: Special metrics and group actions in geometry 9783319675183, 9783319675190 - DOKUMEN.PUB.
- turn791352791search2 — https://link.springer.com/article/10.1007/s40879-022-00565-1; search-returned text/snippets; title: Formal groupoids.
- turn791352791academia9 — https://arxiv.org/abs/2004.09326; search-returned text/snippets; title: Nielsen equivalence in closed 2-orbifold groups.
- turn791352791search3 — https://www-math.umd.edu/gcal_rss.php?html=&seminar_key=AN&year=2021; search-returned text/snippets; title: Algebra-Number Theory.
- turn791352791search4 — https://www.researchgate.net/publication/302523884_Relating_Two_Genus_0_Problems_of_John_Thompson; search-returned text/snippets; title: Relating Two Genus 0 Problems of John Thompson.
- turn791352791search5 — https://www.academia.edu/78752086/Free_Seifert_pieces_of_pseudo_Anosov_flows; search-returned text/snippets; title: Free Seifert pieces of pseudo-Anosov flows.

### p22_search9

- turn236201845search6 — https://www.sciencedirect.com/science/article/pii/0304397583900026/pdf#page=1; search-returned text/snippets; title: PII: 0304-3975(83)90002-6.
- turn236201845search0 — https://www.sciencedirect.com/science/article/pii/0304397583900026; search-returned text/snippets; title: Definability and fast quantifier elimination in algebraically closed fields.
- turn236201845search7 — https://mathscinet.ams.org/mathscinet-getitem?mr=0472827) (https://www.impan.pl/instytut/awanse/materialy-publiczne/doktor_habilitowany/piotr-achinger/opis_kariery_zawodowej.pdf#page=62; search-returned text/snippets; title: [LS77] Herbert Lange and Ulrich Stuhler, *Vektorbündel auf Kurven und Darstellungen der algebraischen Fundamentalgruppe*, Math. Z. **156** (1977), no. 1, 73–83. MR [0472827].
- turn236201845search1 — https://iris.sena.edu.co/EDS/Search?lookfor=%22Lange%2C+Herbert%22&type=AU; search-returned text/snippets; title: Search Results - "Lange, Herbert" :: Library Catalog; operation: Mathematische Zeitschrift. 1977, Vol. 156 Issue 1, p73-83. 11p..
- turn236201845search2 — https://doi.org/10.1090/JAG/747; search-returned text/snippets; title: Journal of Algebraic Geometry.
- turn236201845search3 — https://geodesic.mathdoc.fr/volume/MZ_1977__156/; search-returned text/snippets; title: Mathematische Zeitschrift, Tome 156 (1977).
- turn236201845search4 — https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/tag/03SL; search-returned text/snippets; title: Section 64.3 (03SL): Frobenii—The Stacks project.
- turn236201845search8 — https://math.berkeley.edu/~fengt/FFL.pdf#page=31; search-returned text/snippets; title: Math 249b 2015.
- turn236201845search5 — https://stacks.math.columbia.edu/tag/0CC6; search-returned text/snippets; title: Section 33.36 (0CC6): Frobenii—The Stacks project.

### p22_search10

- turn976937598search33 — https://www.sciencedirect.com/science/article/pii/0304397583900026/pdf#page=1; search-returned text/snippets; title: PII: 0304-3975(83)90002-6.
- turn976937598search0 — https://www.academia.edu/76016550/Definability_and_fast_quantifier_elimination_in_algebraically_closed_fields; search-returned text/snippets; title: Definability and fast quantifier elimination in algebraically closed fields.
- turn976937598search34 — https://d-nb.info/98662909X/34#page=30; search-returned text/snippets; title: 22 # CHAPTER 1. PRELIMINARIES **Remark 1.7.** An.
- turn976937598search1 — https://www.sciencedirect.com/science/article/pii/0304397583900026; search-returned text/snippets; title: Definability and fast quantifier elimination in algebraically closed fields.
- turn976937598search2 — https://books.google.com/books/about/Definability_and_Fast_Quantifier_Elimina.html?id=ZNA5AAAAIAAJ; search-returned text/snippets; title: Definability and Fast Quantifier Elimination in Algebraically Closed Fields.
- turn976937598search3 — https://oamonitor.ireland.openaire.eu/rpo/rcsi/search/publication?pid=10.1016%2F0304-3975%2883%2990002-6; search-returned text/snippets; title: Definability and fast quantifier elimination in algebraically closed fields.
- turn976937598search35 — https://yakovenko.wordpress.com/wp-content/uploads/2016/02/rennes-2016.pdf#page=3; search-returned text/snippets; title: Analgebraic geometry - How much algebraic-like are transcendental solutions of polynomial ODEs?.
- turn976937598search4 — https://scispace.com/papers/definability-and-fast-quantifier-elimination-in-2kurny495p; search-returned text/snippets; title: Definability and fast quantifier elimination in algebraically closed fields.
- turn976937598search5 — https://independent.academia.edu/HeintzJoos; search-returned text/snippets; title: Joos Heintz - Research Profile.
- turn976937598search37 — https://www.mat.uc.cl/archivos/OLD/archivos/File/Dirdoc/Lea%20Herzog-Nicolas%20Munoz.pdf#page=19; search-returned text/snippets; title: [16] Joos Heintz. Definability and fast quantifier elimination in algebraically closed fields. *Theoretical Computer Science*, 24(3):pp. 239–277, 1983..
- turn976937598search38 — https://www.niser.ac.in/~anamay/assets/docs/papers/AlgNatProofs_full.pdf#page=45; search-returned text/snippets; title: [Hei83] Joos Heintz. *Definability and Fast Quantifier Elimination in Algebraically Closed Fields.* *Theor. Comput. Sci.*, 24:239–277, 1983..
- turn976937598search39 — https://webdoc.sub.gwdg.de/ebook/dissts/Paderborn/Scheiblechner2007.pdf#page=82; search-returned text/snippets; title: On the Complexity of Counting.
- turn976937598search6 — https://www.researchgate.net/publication/328063243_Linear_representations_of_random_groups; search-returned text/snippets; title: Linear representations of random groups.
- turn976937598search7 — https://ftp.math.utah.edu/pub/tex/bib/idx/tcs1980/24/3/239_277.html; search-returned text/snippets; title: Entry Heintz:1983:DFQ from tcs1980.bib.
- turn976937598search8 — https://www.researchgate.net/publication/225471452_Extractors_And_Rank_Extractors_For_Polynomial_Sources; search-returned text/snippets; title: Extractors And Rank Extractors For Polynomial Sources.
- turn976937598search9 — https://www.researchgate.net/publication/222551783_On_the_complexity_of_counting_components_of_algebraic_varieties; search-returned text/snippets; title: On the complexity of counting components of algebraic varieties.
- turn976937598search10 — https://portal.mardi4nfdi.de/wiki/Definability_and_fast_quantifier_elimination_in_algebraically_closed_fields; search-returned text/snippets; title: Definability and fast quantifier elimination in algebraically closed fields - MaRDI portal.
- turn976937598search11 — https://openalex.org/keywords/quantifier-elimination; search-returned text/snippets; title: quantifier elimination | OpenAlex.
- turn976937598search12 — https://colab.ws/articles/10.1016%2F0304-3975%2883%2990002-6; search-returned text/snippets; title: Definability and fast quantifier elimination in algebraically closed fields | CoLab.
- turn976937598search13 — https://www.academia.edu/70762988/Linear_Representations_of_Random_Groups; search-returned text/snippets; title: Linear Representations of Random Groups.
- turn976937598search14 — https://www.researchgate.net/publication/255979412_Polynomial_factoring_over_a_finite_field_and_solving_systems_of_algebraic_equations; search-returned text/snippets; title: Polynomial factoring over a finite field and solving systems of algebraic equations.
- turn976937598search15 — https://multimediafluids.uam.elogim.com/core/journals/bulletin-of-the-australian-mathematical-society/article/counting-polynomialtype-exceptional-units-on-algebraic-varieties-over-number-fields/B9B2922F1719D240DFC9807378E3D711; search-returned text/snippets; title: COUNTING POLYNOMIAL-TYPE EXCEPTIONAL UNITS ON ALGEBRAIC VARIETIES OVER NUMBER FIELDS.
- turn976937598search16 — https://www.virascience.com/archive/definability-and-fast-quantifier-elimination-in-algebraically-closed-fields/; search-returned text/snippets; title: Definability and fast quantifier elimination in algebraically closed fields.
- turn976937598search17 — https://www.researchgate.net/publication/268019862_Point_searching_in_real_singularcomplete_intersection_varieties_algorithms_of_intrinsic_complexity; search-returned text/snippets; title: Point searching in real singularcomplete intersection varieties: algorithms of intrinsic complexity.
- turn976937598search18 — https://www.researchgate.net/publication/408209781_Solving_parametric_linear_matrix_inequalities; search-returned text/snippets; title: Solving parametric linear matrix inequalities.
- turn976937598search19 — https://portal.mardi4nfdi.de/wiki/Item%3AQ798314; search-returned text/snippets; title: Definability and fast quantifier elimination in algebraically closed fields - MaRDI portal.
- turn976937598search20 — https://www.researchgate.net/publication/386710086_On_the_geometry_of_polar_varieties; search-returned text/snippets; title: On the geometry of polar varieties.
- turn976937598search21 — https://www.researchgate.net/publication/413770662_Discrepancy_of_geometric_incidences; search-returned text/snippets; title: Discrepancy of geometric incidences.
- turn976937598search22 — https://www.researchgate.net/publication/221564287_Degree_bounds_and_lifting_techniques_for_triangular_sets; search-returned text/snippets; title: Degree bounds and lifting techniques for triangular sets.
- turn976937598search23 — https://www.academia.edu/87262412/On_B%C3%A9zout_inequalities_for_non_homogeneous_polynomial_ideals; search-returned text/snippets; title: On Bézout inequalities for non-homogeneous polynomial ideals.
- turn976937598search24 — https://ru.djvu.online/file/87GFN2nbfbdF7; search-returned text/snippets; title: Intersection Theory - Fulton W. - 1997.
- turn976937598search25 — https://scispace.com/papers/on-the-number-of-sets-definable-by-polynomials-2jfylyj8gx; search-returned text/snippets; title: On the Number of Sets Definable by Polynomials.
- turn976937598search26 — https://www.researchgate.net/publication/234791295_Closed-form_formulas_for_projecting_constructible_sets_in_the_theory_of_algebraically_closed_fields; search-returned text/snippets; title: Closed-form formulas for projecting constructible sets in the theory of algebraically closed fields.
- turn976937598search27 — https://www.researchgate.net/publication/248304958_Variations_by_complexity_theorists_on_three_themes_of_Euler_Bezout_Betti_and_Poincare; search-returned text/snippets; title: Variations by complexity theorists on three themes of Euler, Bezout, Betti, and Poincare.
- turn976937598search28 — https://calwoo.github.io/notes/concepts/algebraic-geometry/note/index.html; search-returned text/snippets; title: Classical Algebraic Geometry: Reference Note - Calvin Woo's blog.
- turn976937598search29 — https://www.academia.edu/101404753/On_the_value_set_of_small_families_of_polynomials_over_a_finite_field_I; search-returned text/snippets; title: On the value set of small families of polynomials over a finite field, I.
- turn976937598search30 — https://www.academia.edu/50226282/Lower_bounds_for_diophantine_approximations; search-returned text/snippets; title: Lower bounds for diophantine approximations.
- turn976937598search31 — https://www.researchgate.net/publication/309460945_Temperedness_of_measures_defined_by_polynomial_equations_over_local_fields; search-returned text/snippets; title: Temperedness of measures defined by polynomial equations over local fields.
- turn976937598search32 — https://epubs.siam.org/eprint/3RADN6DUV6MDWSDXSKBP/full; search-returned text/snippets; title: Constant-Depth Arithmetic Circuits for Linear Algebra Problems.
- turn976937598search42 — https://en.wikipedia.org/wiki/Joos_Ulrich_Heintz; search-returned text/snippets; title: Joos Ulrich Heintz.
- turn976937598search43 — https://en.wikipedia.org/wiki/Glossary_of_algebraic_geometry; search-returned text/snippets; title: Glossary of algebraic geometry.

### p22_search11

- turn802960872search0 — https://stacks.math.columbia.edu/tag/03SC; search-returned text/snippets; title: Theorem 59.83.10 (03SC)—The Stacks project.
- turn802960872search1 — https://stacks.math.columbia.edu/tag/03SB; search-returned text/snippets; title: Section 59.83 (03SB): Cohomology of torsion sheaves on curves—The Stacks project.
- turn802960872search6 — https://jmilne.org/math/CourseNotes/LEC210.pdf#page=95; search-returned text/snippets; title: Lectures on Etale Cohomology.
- turn802960872search7 — https://stacks.math.columbia.edu/download/etale-cohomology.pdf#page=153; search-returned text/snippets; title: ÉTALE COHOMOLOGY 153.
- turn802960872search2 — https://stacks.math.columbia.edu/tag/03RT; search-returned text/snippets; title: Theorem 59.83.11 (03RT)—The Stacks project.
- turn802960872search3 — https://trough.jackmccarthy.org/roadmap/stacks/topics-in-scheme-theory/part-01/59-etale-cohomology/part-07/index.html; search-returned text/snippets; title: 59.87 Base change for… to 59.100 Comparing fppf and étale… - Trough.
- turn802960872search4 — https://riemann.tamnd.com/learn/etale-cohomology/; search-returned text/snippets; title: Étale cohomology · riemann.
- turn802960872search5 — https://stacks.math.columbia.edu/tag/0BF9; search-returned text/snippets; title: Section 39.9 (0BF9): Abelian varieties—The Stacks project.

### p22_search12

- turn762599063search6 — https://holdenlee.github.io/coursework/math/18.787/main.pdf#page=92; search-returned text/snippets; title: Abelian Varieties.
- turn762599063search0 — https://www.math.columbia.edu/~chaoli/docs/AbelianVarieties.html; search-returned text/snippets; title: Abelian Varieties - lccs.
- turn762599063search1 — https://djvu.online/file/2tC7xp3dbqGCh; search-returned text/snippets; title: Abelian varieties - Mumford D..
- turn762599063search7 — https://yifeng-huang-math.github.io/files/notes_2017abelian.pdf#page=22; search-returned text/snippets; title: 2.4 Characteristic Polynomials as Degrees.
- turn762599063search8 — https://www.math.ru.nl/~bmoonen/BookAV/Endoms.pdf#page=6; search-returned text/snippets; title: Chapter XII..
- turn762599063search9 — https://hahn-lheem.apps.math.cnrs.fr/exp/weil.pdf#page=12; search-returned text/snippets; title: THE WEIL CONJECTURES FOR ABELIAN VARIETIES.
- turn762599063search2 — https://kskedlaya.org/weil-cohom/chapter-6.html; search-returned text/snippets; title: RH for abelian varieties.
- turn762599063search10 — https://www.math.columbia.edu/~calebji/RH-abelian-varieties.pdf#page=4; search-returned text/snippets; title: The Weil Conjectures for Abelian Varieties.
- turn762599063search3 — https://www.researchgate.net/publication/346241267_On_matrices_of_endomorphisms_of_abelian_varieties; search-returned text/snippets; title: On matrices of endomorphisms of abelian varieties.
- turn762599063search4 — https://www.webkkk.net/TauCetiProject/TauCetiRoadmap/blob/main/TauCetiRoadmap/AbelianSchemesAndArithmeticModuli/README.md; search-returned text/snippets; title: TauCetiRoadmap/TauCetiRoadmap/AbelianSchemesAndArithmeticModuli/README.md at main · TauCetiProject/TauCetiRoadmap · GitHub.
- turn762599063search5 — https://ru.scribd.com/document/1014556685/An-Introduction-to-the-Langlands-Program-D-Bump-J-W-Cogdell-E-de-Shalit-D-Gaitsgory-E-1-2004-Birkhauser-Boston-9780817632113; search-returned text/snippets; title: An Introduction To The Langlands Program - D - Bump, J - W - Cogdell, E - de Shalit, D - Gaitsgory, E - 1, 2004 - Birkhäuser Boston - 9780817632113 - Anna's Archive | PDF.

### p22_search13

- turn679489181search7 — https://stacks.math.columbia.edu/download/discriminant.pdf#page=1; search-returned text/snippets; title: DISCRIMINANTS AND DIFFERENTS.
- turn679489181search0 — https://stacks.math.columbia.edu/tag/0BTC; search-returned text/snippets; title: Section 49.9 (0BTC): The different—The Stacks project.
- turn679489181search1 — https://stacks.math.columbia.edu/tag/0BIE; search-returned text/snippets; title: Section 9.20 (0BIE): Trace and norm—The Stacks project.
- turn679489181search2 — https://stacks.math.columbia.edu/tag/0C1B; search-returned text/snippets; title: Section 53.12 (0C1B): Riemann-Hurwitz—The Stacks project.
- turn679489181search3 — https://stacks.math.columbia.edu/tag/0BSD; search-returned text/snippets; title: Section 58.13 (0BSD): Ramification theory—The Stacks project.
- turn679489181search4 — https://stacks.math.columbia.edu/tag/09E3; search-returned text/snippets; title: Section 15.114 (09E3): Galois extensions and ramification—The Stacks project.
- turn679489181search5 — https://stacks.math.columbia.edu/tag/0BUA; search-returned text/snippets; title: Lemma 58.13.5 (0BUA)—The Stacks project.
- turn679489181search6 — https://stacks.math.columbia.edu/tag/0BU4; search-returned text/snippets; title: Definition 15.114.7 (0BU4)—The Stacks project.
- turn679489181search8 — https://stacks.math.columbia.edu/download/more-algebra.pdf#page=335; search-returned text/snippets; title: MORE ON ALGEBRA 335.

### p22_search14

- turn945831126search0 — https://stacks.math.columbia.edu/tag/0EIW; search-returned text/snippets; title: Section 52.18 (0EIW): A distance function—The Stacks project.
- turn945831126search1 — https://stacks.math.columbia.edu/tag/0B5B; search-returned text/snippets; title: Section 53.5 (0B5B): Riemann-Roch—The Stacks project.
- turn945831126search2 — https://stacks.math.columbia.edu/tag/0BS6; search-returned text/snippets; title: Lemma 53.5.2 (0BS6): Riemann-Roch—The Stacks project.
- turn945831126search3 — https://stacks.math.columbia.edu/tag/0ELV; search-returned text/snippets; title: Part 3 (0ELV): Topics in Scheme Theory—The Stacks project.
- turn945831126search4 — https://stacks.math.columbia.edu/tag/0E6X; search-returned text/snippets; title: Section 109.21 (0E6X): Semistable curves—The Stacks project.

### p22_primary_open1

- turn906809479view0 — https://arxiv.org/pdf/1512.03235; retrieved text extraction; title: (https://arxiv.org/pdf/1512.03235); operation: open({"ref_id":"https://arxiv.org/pdf/1512.03235","lineno":null}); displayed lines: 0–174.
- turn906809479view1 — https://page.mi.fu-berlin.de/esnault/preprints/helene/141_ess.pdf; retrieved text extraction; title: (https://page.mi.fu-berlin.de/esnault/preprints/helene/141_ess.pdf); operation: open({"ref_id":"https://page.mi.fu-berlin.de/esnault/preprints/helene/141_ess.pdf","lineno":null}); displayed lines: 0–224.

### p22_primary_open2

- turn414350613view0 — https://www.sciencedirect.com/science/article/pii/0304397583900026/pdf; failed open; title: Internal Error (); operation: open({"ref_id":"https://www.sciencedirect.com/science/article/pii/0304397583900026/pdf","lineno":null});.
- turn414350613view1 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: open({"ref_id":"https://arxiv.org/pdf/math/0206203","lineno":null}); displayed lines: 0–184.
- turn414350613view2 — https://stacks.math.columbia.edu/tag/0BMB; retrieved text extraction; title: Lemma 58.21.4 (0BMB): Purity of branch locus—The Stacks project; operation: open({"ref_id":"https://stacks.math.columbia.edu/tag/0BMB","lineno":null}); displayed lines: 0–82.

### p22_primary_open3

- turn415652033view0 — https://arxiv.org/pdf/1701.04341; retrieved text extraction; title: (https://arxiv.org/pdf/1701.04341); operation: open({"ref_id":"https://arxiv.org/pdf/1701.04341","lineno":null}); displayed lines: 0–8.
- turn415652033view1 — https://www.sciencedirect.com/science/article/pii/0304397583900026; failed open; title: Internal Error (); operation: open({"ref_id":"https://www.sciencedirect.com/science/article/pii/0304397583900026","lineno":null});.
- turn415652033view2 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: find({"ref_id":"turn414350613view1","pattern":"1.7."}); displayed lines: 2828–2833, 8209–8229, 8241–8253, 11588–11623, 11664–11676, 12381–12382, 12394–12399.
- turn415652033view3 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: find({"ref_id":"turn414350613view1","pattern":"3.1."}); displayed lines: 3124–3141, 8367–8392, 8428–8434, 13654–13668, 13682–13696, 17651–17663, 17670–17688, 17719–17724, 17927–17933, 17943–17972, 18000–18022, 18414–18450, 18623–18641.

### p22_primary_open4

- turn102754513view0 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: open({"ref_id":"turn414350613view1","lineno":11540}); displayed lines: 11489–11604.
- turn102754513view1 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: open({"ref_id":"turn414350613view1","lineno":11628}); displayed lines: 11588–11707.
- turn102754513view2 — https://www.academia.edu/76016550/Definability_and_fast_quantifier_elimination_in_algebraically_closed_fields; retrieved text extraction; title: (PDF) Definability and fast quantifier elimination in algebraically closed fields | Academia; operation: open({"ref_id":"https://www.academia.edu/76016550/Definability_and_fast_quantifier_elimination_in_algebraically_closed_fields","lineno":null}); displayed lines: 0–10.

### p22_primary_open5

- turn488014810view0 — https://djvu.online/file/2tC7xp3dbqGCh; retrieved text extraction; title: Abelian varieties - Mumford D.; operation: open({"ref_id":"https://djvu.online/file/2tC7xp3dbqGCh","lineno":null}); displayed lines: 0–185.
- turn488014810view1 — https://stacks.math.columbia.edu/tag/03SC; retrieved text extraction; title: Theorem 59.83.10 (03SC)—The Stacks project; operation: open({"ref_id":"https://stacks.math.columbia.edu/tag/03SC","lineno":null}); displayed lines: 0–86.
- turn488014810view2 — https://stacks.math.columbia.edu/tag/0BF9; retrieved text extraction; title: Section 39.9 (0BF9): Abelian varieties—The Stacks project; operation: open({"ref_id":"https://stacks.math.columbia.edu/tag/0BF9","lineno":null}); displayed lines: 0–67.

### p22_primary_open6

- turn368424453view0 — https://djvu.online/file/2tC7xp3dbqGCh; retrieved text extraction; title: Abelian varieties - Mumford D.; operation: open({"ref_id":"turn488014810view0","lineno":5643}); displayed lines: 5516–5913.

### p22_primary_open7

- turn297789096search0 — https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/tag/0BTC; search-returned text/snippets; title: Section 49.9 (0BTC): The different—The Stacks project.
- turn297789096search1 — https://trough.jackmccarthy.org/roadmap/stacks/topics-in-scheme-theory/part-01/49-discriminants-and-differents/part-01/index.html; search-returned text/snippets; title: 49.2 Dualizing modules for… to 49.15 Comparison with duality… - Trough.
- turn297789096search24 — https://arxiv.cnoctave.top/pdf/2610.03909#page=16; search-returned text/snippets; title: Ramification invariants of pure extensions.
- turn297789096search2 — https://kokunoyumeto.github.io/stacks-zh-hans-cn/en/discriminant.html; search-returned text/snippets; title: Discriminants and Differents · Stacks.
- turn297789096search25 — https://m.mathnet.ru/links/8df0a7c6038c20b226b73d013208399b/sigma1894.pdf#page=22; search-returned text/snippets; title: 22 J. Komeda, S. Matsutani and E. Previato.
- turn297789096search3 — https://openmaths.org/courses/NOE-ABS/NOE-ABS-04.html; search-returned text/snippets; title: Three differents · The abstract theory of ideals.
- turn297789096search4 — https://trough.jackmccarthy.org/roadmap/atlas/algebra-number-theory/ring-theory/ramification/index.html; search-returned text/snippets; title: Ramification theory - Trough.
- turn297789096search5 — https://www.researchgate.net/publication/316073014_The_Dedekind_different_of_a_Cayley-Bacharach_scheme; search-returned text/snippets; title: The Dedekind different of a Cayley–Bacharach scheme.
- turn297789096search6 — https://abstractmath.org/discrete-math/transitive-relations/; search-returned text/snippets; title: Transitive relations | Discrete Mathematics class notes.
- turn297789096search7 — https://www.academia.edu/126003306/The_Dedekind_different_of_a_Cayley_Bacharach_scheme; search-returned text/snippets; title: The Dedekind different of a Cayley–Bacharach scheme.
- turn297789096search8 — https://www.degruyterbrill.com/document/doi/10.1515/crelle-2017-0045/html; search-returned text/snippets; title: Duality and socle generators for residual intersections.
- turn297789096search26 — https://www.cambridge.org/core/services/aop-cambridge-core/content/view/31A476EB607A380A7038E0DD2D1C5594/S0027763000013179a.pdf/div-class-title-on-ramification-theory-in-projective-orders-div.pdf#page=2; search-returned text/snippets; title: 122 SHIZUO ENDO Σ, the image, \(Trd_{\Sigma/K}(\.
- turn297789096search9 — https://www.academia.edu/126003562/Characterizations_of_zero_dimensional_complete_intersections; search-returned text/snippets; title: Characterizations of zero-dimensional complete intersections.
- turn297789096search10 — https://deicyde.github.io/atlas-lean/roadmap/RingTheory/ramification/different-and-discriminant-ideals/index.html; search-returned text/snippets; title: Different and discriminant ideals - ATLAS.
- turn297789096search11 — https://kokunoyumeto.github.io/open-math-courses-public/courses/NT-ANT/the-different-and-the-discriminant.html; search-returned text/snippets; title: The different and the discriminant · Number fields.
- turn297789096search27 — https://ssmr.ro/bulletin/pdf/60-4/articol_3.pdf#page=1; search-returned text/snippets; title: Bull. Math. Soc. Sci. Math. Roumanie.
- turn297789096search28 — https://www.impan.pl/shop/publication/transaction/download/product/91909#page=1; search-returned text/snippets; title: STUDIA MATHEMATICA 235 (3) (2016).
- turn297789096search12 — https://www.scribd.com/document/1031608094/Pete-L-Clark-Algebraic-Number-Theory-I; search-returned text/snippets; title: Pete L. Clark - Algebraic Number Theory I | PDF | Ring (Mathematics) | Field (Mathematics).
- turn297789096search29 — https://courses.grainger.illinois.edu/cs173/fa2008/Lectures/lect_31.pdf#page=3; search-returned text/snippets; title: Notice that \(a\), \(b\), and \(c\) do not all have to be different elements. For example, if \((x,y)\) and \((y,x)\) are in the relation, then transitivity requires that \((x,x)\) also be in the relation..
- turn297789096search13 — https://math.stackexchange.com/questions/2999865/is-1-1-1-2-1-3-3-3-transitive; search-returned text/snippets; title: relations - Is {(1,1), (1,2),(1,3),(3,3)} transitive? - Mathematics Stack Exchange.
- turn297789096search14 — https://mfleck.cs.illinois.edu/building-blocks/version-1.4/relations.html; search-returned text/snippets; title: Building Blocks.
- turn297789096search15 — https://people.math.carleton.ca/~kcheung/math/books/giam-ON/html/sec-rel-props.html; search-returned text/snippets; title: A Gentle Introduction to the Art of Mathematics.
- turn297789096view0 — https://stacks.math.columbia.edu/tag/0BW0; retrieved text extraction; title: Section 49.8 (0BW0): The Dedekind different—The Stacks project; operation: open({"ref_id":"https://stacks.math.columbia.edu/tag/0BW0","lineno":null}); displayed lines: 0–46.
- turn297789096view1 — https://stacks.math.columbia.edu/tag/0C1B; retrieved text extraction; title: Section 53.12 (0C1B): Riemann-Hurwitz—The Stacks project; operation: open({"ref_id":"https://stacks.math.columbia.edu/tag/0C1B","lineno":null}); displayed lines: 0–38.
- turn297789096view2 — https://stacks.math.columbia.edu/tag/0BUA; retrieved text extraction; title: Lemma 58.13.5 (0BUA)—The Stacks project; operation: open({"ref_id":"https://stacks.math.columbia.edu/tag/0BUA","lineno":null}); displayed lines: 0–43.

### p22_primary_open8

- turn488860825view0 — https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/algebra.pdf; retrieved text extraction; title: doi:10.1016/S0021-8693(03)00288-6; operation: open({"ref_id":"https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/algebra.pdf","lineno":150}); displayed lines: 119–232.
- turn488860825view1 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: open({"ref_id":"https://arxiv.org/pdf/math/0206203","lineno":12000}); displayed lines: 11960–12063.
- turn488860825view2 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: open({"ref_id":"https://arxiv.org/pdf/math/0206203","lineno":3820}); displayed lines: 3793–3874.

### p22_primary_open9

- turn408084435view0 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: open({"ref_id":"https://arxiv.org/pdf/math/0206203","lineno":14050}); displayed lines: 14050–14054.
- turn408084435view1 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: find({"ref_id":"https://arxiv.org/pdf/math/0206203","pattern":"2g"}); displayed lines: 11117–11127, 11802–11841, 12430–12444, 13112–13117, 17184–17198, 17281–17284.
- turn408084435view2 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: find({"ref_id":"https://arxiv.org/pdf/math/0206203","pattern":"Corollaire 3.8"}); displayed lines: 3124–3141, 4073–4086, 4943–4947, 4963–4992, 8367–8380, 8404–8427, 9861–9877, 11945–11946, 11966–11971, 12026–12031, 12199–12250, 18215–18229.

### p22_primary_open10

- turn929440592view0 — https://stacks.math.columbia.edu/tag/0B9T; retrieved text extraction; title: Lemma 36.32.2 (0B9T)—The Stacks project; operation: open({"ref_id":"https://stacks.math.columbia.edu/tag/0B9T","lineno":null}); displayed lines: 0–68.
- turn929440592view1 — https://stacks.math.columbia.edu/tag/0BS6; retrieved text extraction; title: Lemma 53.5.2 (0BS6): Riemann-Roch—The Stacks project; operation: open({"ref_id":"https://stacks.math.columbia.edu/tag/0BS6","lineno":null}); displayed lines: 0–74.
- turn929440592view2 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: open({"ref_id":"https://arxiv.org/pdf/math/0206203","lineno":11572}); displayed lines: 11536–11663.
- turn929440592view3 — https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/algebra.pdf; retrieved text extraction; title: doi:10.1016/S0021-8693(03)00288-6; operation: open({"ref_id":"https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/algebra.pdf","lineno":0}); displayed lines: 0–70.

### p22_primary_find1

- turn796792087view0 — https://arxiv.org/pdf/1512.03235; retrieved text extraction; title: (https://arxiv.org/pdf/1512.03235); operation: find({"ref_id":"turn906809479view0","pattern":"2.39"}); displayed lines: 15–47, 585–633.
- turn796792087view1 — https://arxiv.org/pdf/1512.03235; retrieved text extraction; title: (https://arxiv.org/pdf/1512.03235); operation: find({"ref_id":"turn906809479view0","pattern":"finite rank"}); displayed lines: 15–47, 585–633.
- turn796792087view2 — https://page.mi.fu-berlin.de/esnault/preprints/helene/141_ess.pdf; retrieved text extraction; title: (https://page.mi.fu-berlin.de/esnault/preprints/helene/141_ess.pdf); operation: find({"ref_id":"turn906809479view1","pattern":"Proposition 2.1"}); displayed lines: 106–122, 323–518, 918–946.

### p22_primary_find2

- turn634132727view0 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: open({"ref_id":"turn414350613view1","lineno":11518}); displayed lines: 11494–11539.
- turn634132727view1 — https://arxiv.org/pdf/1701.04341; retrieved text extraction; title: (https://arxiv.org/pdf/1701.04341); operation: find({"ref_id":"turn415652033view0","pattern":"degree of"}); displayed lines: 9–102, 924–933, 972–1140, 1448–1459, 1519–1523.
- turn634132727view2 — https://arxiv.org/pdf/1701.04341; retrieved text extraction; title: (https://arxiv.org/pdf/1701.04341); operation: find({"ref_id":"turn415652033view0","pattern":"Proposition 2.1"}); displayed lines: 1043–1106.

### p22_primary_find3

- turn707841661view0 — https://www.academia.edu/76016550/Definability_and_fast_quantifier_elimination_in_algebraically_closed_fields; retrieved text extraction; title: (PDF) Definability and fast quantifier elimination in algebraically closed fields | Academia; operation: find({"ref_id":"turn102754513view2","pattern":"Bezout-Inequality"}); displayed lines: 0–5, 14, 73, 84–90.
- turn707841661view1 — https://www.academia.edu/76016550/Definability_and_fast_quantifier_elimination_in_algebraically_closed_fields; retrieved text extraction; title: (PDF) Definability and fast quantifier elimination in algebraically closed fields | Academia; operation: find({"ref_id":"turn102754513view2","pattern":"Corollary"}); displayed lines: 71, 86–89, 121, 123, 128–133, 151, 156–163, 169.
- turn707841661view2 — https://www.academia.edu/76016550/Definability_and_fast_quantifier_elimination_in_algebraically_closed_fields; retrieved text extraction; title: (PDF) Definability and fast quantifier elimination in algebraically closed fields | Academia; operation: find({"ref_id":"turn102754513view2","pattern":"Proposition 2"}); displayed lines: 53–55, 71–80.

### p22_primary_find4

- turn989869979view0 — https://djvu.online/file/2tC7xp3dbqGCh; retrieved text extraction; title: Abelian varieties - Mumford D.; operation: find({"ref_id":"turn488014810view0","pattern":"characteristic polynomial"}); displayed lines: 3552–3569, 6411–6426, 6495–6533, 7027–7043, 7971–8040, 8140–8168, 8291–8307.
- turn989869979view1 — https://djvu.online/file/2tC7xp3dbqGCh; retrieved text extraction; title: Abelian varieties - Mumford D.; operation: find({"ref_id":"turn488014810view0","pattern":"determinant"}); displayed lines: 1007–1083, 4857–4882, 5126–5144, 5605–5650, 6624–6647.
- turn989869979view2 — https://djvu.online/file/2tC7xp3dbqGCh; retrieved text extraction; title: Abelian varieties - Mumford D.; operation: find({"ref_id":"turn488014810view0","pattern":"180"}).

### p22_primary_find5

- turn761185246view0 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: find({"ref_id":"turn414350613view1","pattern":"Corollaire 3.8"}); displayed lines: 3124–3141, 4073–4086, 4943–4945, 4963–4975, 4987–4992, 8404–8427, 9861–9877, 12199–12208, 12213–12250, 18215–18229.
- turn761185246view1 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: find({"ref_id":"turn414350613view1","pattern":"Théorème 3.8"}); displayed lines: 12199–12208, 12218–12227.
- turn761185246view2 — https://arxiv.org/pdf/math/0206203; retrieved text extraction; title: arXiv:math/0206203v2 [math.AG] 4 Jan 2004; operation: find({"ref_id":"turn414350613view1","pattern":"Théorème 7.3"}); displayed lines: 722–733, 758–764, 796–804, 3850–3857, 4537–4543, 7062–7080, 8349–8366, 9202–9217, 9240–9259, 9313–9328, 18834–18860.



## Appendix B. Delegated cover reconstruction exposure record

The following is the exposure record from the independently frozen cover-only child note. These are the child's direct exposures, subsequently disclosed to this reconstructor by reading that frozen note. My own subsequent primary-source opens are separately listed in Appendix A. The child's first-person wording is retained as a provenance record.


All exposures below occurred in this child reconstruction on 2026-12-07. Search-engine results displayed snippets even for irrelevant or secondary pages. Those are logged as exposure, not cited as mathematical authority. I relied only on the primary/official texts identified above. No target-paper search was made. No search result was intentionally opened except where explicitly recorded. The result IDs are audit locators, not citations in the mathematical proof.

### E1: initial system-2 search, result family `turn753348407`

Queries: `lifting finite covers curves prescribed local lift characteristic zero formal patching finite separable morphism`; `Harbater lifting covers curves local global principle formal patching mixed characteristic`.

Snippet exposures (all returned entries):

* `search0`: https://doi.org/10.4171/cmh/317 — Harbater–Hartmann–Krashen cohomology patching; irrelevant to the proof.
* `search19`: https://www.numdam.org/item/10.24033/asens.2150.pdf#page=12 — Chinburg–Guralnick–Harbater local lifting and Galois local–global snippets.
* `search20`: https://www2.math.upenn.edu/~harbater/cghlifting.pdf#page=4 — Galois local–global argument snippet.
* `search21`: https://repository.upenn.edu/bitstreams/7249c93a-ff9a-40ff-8e38-e3bd5e66ff3d/download#page=22 — local–global lifting reference snippet.
* `search22`: https://www2.math.upenn.edu/~harbater/ksdh9707c.pdf#page=1 — Harbater–Stevenson formal-patching abstract.
* `search1`: https://doi.org/10.1112/S0010437X19007632 — Berkovich patching abstract, irrelevant.
* `search23`: https://www2.math.upenn.edu/~harbater/locallift.pdf#page=1 — local lifting/KGB abstract.
* `search2`: https://www.cambridge.org/core/journals/compositio-mathematica/article/abs/patching-over-berkovich-curves-and-quadratic-forms/EC6721043EEA984CE215DE203A821F7A — “Patching over Berkovich curves and quadratic forms”; unused.
* `search3`: https://shamra-academia.com/en/show/3a43abff381530 — local-to-global extension abstract, unused.
* `search4`: https://doi.org/10.4171/cmh/276 — homogeneous-space patching, irrelevant.
* `search5`: https://math.nyu.edu/dynamic/calendars/seminars/algebraic-geometry-seminar/875/ — seminar snippet, unused.
* `search24`: https://ahgt.math.cnrs.fr/assets/pdf/AGA%20Summer%202023%20program.pdf#page=1 — workshop program, unused.
* `search6`: https://www.cambridge.org/core/books/abs/galois-groups-and-fundamental-groups/patching-and-galois-theory/96D29C067A61D1C341B4086ED4CE97E5 — Harbater chapter overview.
* `search7`: https://www.sciencedirect.com/science/article/abs/pii/S0021869324005040 — elementary abelian lifting abstract, unused.
* `search8`: https://www.researchgate.net/publication/314237474_Lifting_of_curves_with_automorphisms — Galois local–global snippet.
* `search9`: https://openmaths.org/courses/AG-LCL/lefschetz-for-finite-etale-covers.html — unverified secondary exposition, not relied on.
* `search10`: https://amathew.wordpress.com/2011/06/18/lifting-smooth-curves-to-characteristic-zero/ — base-lifting exposition, not relied on.
* `search11`: https://www.academia.edu/165011673/Oort_groups_and_lifting_problems — Galois lifting snippet.
* `search12`: https://www.researchgate.net/publication/376705836_LOCAL_SECTIONS_OF_ARITHMETIC_FUNDAMENTAL_GROUPS_OFp-ADIC_CURVES — patching snippet, unused.
* `search13`: https://www.researchgate.net/publication/2122137_On_a_compactification_of_a_Hurwitz_space_in_the_wild_case — deformation snippet, unused.
* `search14`: https://www.researchgate.net/publication/264535200_Abhyankar%27s_conjectures_in_Galois_theory_Current_status_and_future_directions — survey snippet, unused.
* `search15`: https://openmaths.org/courses/AG-FSE/AG-FSE-06.html — unverified exposition, not relied on.
* `search16`: https://www.academia.edu/2350987/The_liftability_of_elliptic_surfaces — separable-cover local–global snippet, unused.
* `search17`: https://www.researchgate.net/publication/410887589_Simply_branched_covers_of_curves_and_wild_conductor_exponents — deformation snippet, unused.
* `search18`: https://amathew.wordpress.com/tag/lifting-to-characteristic-zero/ — base-lifting exposition, unused.
* `academia27`: https://arxiv.org/abs/1105.1530 — local lifting survey abstract, unused.
* `academia28`: https://arxiv.org/abs/0903.0293 — KGB local lifting abstract, unused.
* `academia29`: https://arxiv.org/abs/1703.01191 — lifting automorphisms abstract, unused.
* `academia30`: https://arxiv.org/abs/2002.10000 — low-gonal lifting abstract, unused.
* `search31`: https://en.wikipedia.org/wiki/Formally_smooth_map — incidental definition snippet, unused.
* `search32`: https://en.wikipedia.org/wiki/Valuative_criterion — incidental definition snippet, unused.
* `search33`: https://en.wikipedia.org/wiki/Unramified_morphism — incidental definition snippet, unused.
* `search34`: https://en.wikipedia.org/wiki/Morphism_of_schemes — incidental definition snippet, unused.
* `search35`: https://en.wikipedia.org/wiki/H_topology — incidental snippet, unused.
* `search36`: https://en.wikipedia.org/wiki/Lift_(mathematics) — incidental snippet, unused.

### E2: system-1 verification search, family `turn449921967`

Queries: `"finite morphisms" "lifting" "curves" "formal patching"`; `"separable" "cover" "lifting" "local-global" "Harbater" "non-Galois"`; `Harbater patching formal covers theorem finite covers equivalence categories`.

* `search4`: https://library.slmath.org/books/Book41/files/harbater.pdf#page=1 — chapter abstract and contents.
* `search5`: same PDF, `#page=41` — Theorem 3.2.4 finite-algebra/cover patching statement snippet.
* `search0`: https://www.researchgate.net/publication/2099306_Wild_ramification_and_a_vanishing_cycles_formula — snippet included Saïdi Proposition 1.6, including non-Galois scope; this led to primary-source verification.
* `search1`: https://www.researchgate.net/publication/314237474_Lifting_of_curves_with_automorphisms — longer Galois lifting/local–global snippets, unused.
* `search2`: https://www.researchgate.net/publication/2116515_Stable_reduction_of_finite_covers_of_curves — lifting/reduction abstract snippets, unused.
* `search6`: Harbater PDF above, `#page=12` — Riemann existence overview snippet.
* `search7`: https://www2.math.upenn.edu/~harbater/ksdh9707c.pdf#page=1 — formal thickening theorem overview, unused.
* `search3`: https://paperzz.com/doc/7133878/wild-ramification-and-a-vanishing-cycles-formula — secondary mirror snippet, not relied on.

### E3: locating Saïdi's primary text and opening Harbater, family `turn302387474`

Queries: `Mohamed Saidi "Wild ramification and a vanishing cycles formula" arxiv`; `Saidi "Wild ramification and a vanishing cycles formula" 1.6`.

* `academia12`: https://arxiv.org/abs/math/0106248 — title, author, date, and abstract snippet.
* `search0`: https://www.sciencedirect.com/science/article/pii/S0021869303002886 — publication metadata and abstract.
* `search14`: https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/algebra.pdf#page=1 — author-hosted published primary PDF located.
* `search1`: ResearchGate Saïdi locator from E2 — abstract and introduction snippet.
* `search2`: Paperzz locator from E2 — abstract snippet.
* `search3`: https://groups.google.com/g/sci.math.research/c/f-eyBAp35jE — historical arXiv listing, unused.
* `search4`: https://scirate.com/search?q=au%3ASaidi_M+in%3Amath — bibliographic snippet, unused.
* `search5`: https://archive.mpim-bonn.mpg.de/view/creators/Saidi%3D3AM%3D2E%3D3A%3D3A.default.html — bibliographic snippet.
* `search19`: https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/okayama.pdf#page=26 — bibliography snippet, unused.
* `search6`: https://archive.mpim-bonn.mpg.de/view/divisions/res%3D5Fpre/2001.html — bibliography snippet.
* `search20`: https://www.math.okayama-u.ac.jp/mjou/mjou49/_07_Saidi.pdf#page=26 — bibliography snippet, unused.
* `search7`: https://link.springer.com/article/10.1186/s40687-014-0019-0 — harmonic-morphism citation snippet, unused.
* `search8`: https://www.researchgate.net/publication/283247163_On_the_existence_of_a_torsor_structure_for_Galois_covers_over_a_complete_discrete_valuation_ring — bibliography snippet, unused.
* `search9`: https://www.researchgate.net/publication/304350603_Galois_covers_of_type_pp_vanishing_cycles_formula_and_the_existence_of_torsor_structures — bibliography snippet, unused.
* `search22`: https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1521-3.pdf#page=6 — bibliography snippet, unused.
* `search10`: https://www.researchgate.net/publication/340140877_On_etale_fundamental_groups_of_formal_fibres_of_p-adic_curves — bibliography snippet, unused.
* `search26`: https://empslocal.ex.ac.uk/people/staff/ms220/Site/Manuscripts_files/witt.pdf#page=54 — bibliography snippet, unused.
* `search11`: https://www.numdam.org/articles/10.24033/asens.1586/ — bibliography snippet, unused.
* `search27`: https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/publRIMS1.pdf#page=24 — bibliography snippet, unused.
* **Open `view0`:** https://library.slmath.org/books/Book41/files/harbater.pdf — 112-page PDF, extraction returned garbled text (30,545 lines indexed). Only the displayed garbled opening extraction was exposed. This was an unusable text extraction, not a verified reading of the chapter; its search snippets above were readable but were not used as the main patching authority.

### E4–E5: primary Saïdi full-text section reads

* `turn777779941view0`: opened the published author PDF from E3; initial extraction exposed pages 108–110, including setup and Proposition 1.2.
* `turn777779941view1`: opened https://arxiv.org/pdf/math/0106248 ; initial extraction exposed preprint pages 1–4, including Proposition 1.6.
* `turn483618738view0`: opened the published PDF at extraction line 150; exposed pp. 111–112, Proposition 1.6 and its proof, plus adjacent page-113 opening. This is the nearest-proof exposure relied on.
* `turn483618738view1`: opened the preprint at line 168; exposed preprint pp. 3–5, Proposition 1.6 and its proof.
* `turn483618738view2`: opened the published PDF at line 970 to read references; returned pp. 127–128, including adjacent variation-of-different material and the bibliography. The adjacent mathematical material was not used.

### E6: locating a primary base-lifting statement, family `turn849236262`

Queries: `site.stacks.math.columbia.edu smooth proper curve lift complete discrete valuation ring characteristic zero`; `site.stacks.math.columbia.edu deformation smooth curve obstruction H2 lifting`; `SGA 1 Exposé III Corollaire 7.4 courbes relèvement caractéristique zero`.

* `search0`: https://stacks.math.columbia.edu/tag/0CDI — good reduction/minimal model lemma snippet, unused.
* `search1`: https://stacks.math.columbia.edu/tag/0DZT — smooth locus of curve stack/deformations snippet, unused.
* `search2`: https://stacks.math.columbia.edu/tag/0CDB — semistable reduction snippets, unused.
* `search3`: https://grothendiecksga.com/read/sga4/fr/XVIII-1.html — SGA1 III7.4 citation in an unverified rehosted exposition; used only to locate the original theorem, not as authority.
* `search6`: https://sites.math.washington.edu/~jarod/moduli-versions/moduli-1-5-26.pdf#page=156 — deformation obstruction snippet, unused.
* `search7`: https://indico.ictp.it/event/a0255/session/14/contribution/9/material/0/0.pdf#page=45 — curve-lifting exposition snippet, unused.
* `search8`: https://math.uchicago.edu/~amathew/pi1.pdf#page=7 — curve-lifting exposition snippet, unused.
* `search4`: Academia Oort-groups locator from E1 — explicit SGA1 III7.4 citation snippet.
* `search5`: https://grothendiecksga.com/read/sga1/fr/III-2.html — unverified rehosted formal-smoothness text, not relied on.

### E7: SGA 1 primary edition, family `turn459972132`

Queries: `SGA 1 "Corollaire 7.4" "courbe"`; `SGA1 III 7.4 Revêtements étales groupe fondamental pdf`.

* `search24`: https://nzdr.ru/data/media/biblio/kolxoz/M/MA/MAg/EGA-SGA/Grothendieck%20A.%2C%20et%20al.%20SGA%201..%20Revetements%20etales%20et%20groupe%20fondamental%20%28fr%29%28free%20web%20version%2C%202002%29%28343s%29_MAg_.pdf#page=86 — mirror snippet of III7.4, not opened.
* `search0`: https://link.springer.com/book/10.1007/BFb0058656 — publisher metadata.
* `search1`: https://library.slmath.org/nonmsri/sga/sga/ps/index.html — archive index snippet.
* `search2`: https://books.google.com/books/about/Rev%C3%AAtements_%C3%A9tales_et_groupe_fondament.html?id=69lUAAAAYAAJ — metadata snippet.
* `search3`: https://wstein.org/sga/sga/ps/index.html — archive index snippet.
* `search4`: https://wstein.org/sga/ — archive index snippet.
* `search5`: https://stacks.math.columbia.edu/bibliography/SGA1 — bibliography snippet.
* `search6`: https://jcreinhold.github.io/sga/i/00-title-preface.html — unverified translation preface snippet, unused.
* `search7`: https://smf.emath.fr/publications/revetements-etales-et-groupe-fondamental-sga-1-seminaire-de-geometrie-algebrique-du — publisher metadata.
* `search8`: https://fr.scribd.com/document/746087845/SGA-1-par-A-Grothendieck — incidental mirror snippet, unused.
* `search9`: https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/bibliography/SGA1 — bibliography mirror snippet.
* `search25`: https://denisevellachemla.eu/AG-bibliotex.pdf#page=6 — bibliography snippet, unused.
* `search10`: https://books.google.com/books/about/Revetements_etales_et_groupe_fondamental.html?id=gFtayQEACAAJ — metadata snippet.
* `search26`: https://pi.math.cornell.edu/~dkmiller/bin/sga1.pdf#page=3 — retypeset edition preface snippet.
* `search11`: https://wstein.org/sga/index.html — archive index snippet.
* `search12`: https://doi.org/10.48550/arxiv.math/0206203 — primary edition metadata.
* `search27`: https://imag.umontpellier.fr/~romagny/etudiants/Savel.pdf#page=2 — thesis summary snippet, unused.
* `search28`: https://www.numdam.org/item/10.24033/bsmf.2563.pdf#page=29 — bibliography snippet, unused.
* `search29`: https://theses.md.univ-paris-diderot.fr/Desjardins_julie_1_va_20161118.pdf#page=88 — irrelevant corollary-number snippet.
* `search13`: https://grothendiecksga.com/glossary.html — unverified index snippet, unused.
* **Open `view0`:** https://arxiv.org/pdf/math/0206203 — 343-page primary retypeset edition, extraction exposed opening preface/introduction (pages 0–6). Loading/indexing the PDF is distinguished here from reading all 343 pages; only later requested locations were substantively read.

### E8: SGA 1 targeted finds, family `turn453250592`

* `view0`, find `Toute courbe lisse`: exposed III7.3–7.4 at PDF page 85, used.
* `view1`, find `caract´eristique nulle`: returned multiple surrounding locations, PDF pages 211, 224, 232, 235–236, 316–317. These concern exact sequences, curve fundamental groups/specialization, unirational varieties, and relative constructibility. They were exposed but not imported into the proof.
* `view2`, find `Théorème 5.1`: returned many unrelated theorem-number matches at PDF pages 20–22, 58–61, 205–206, 266–268, 270, 325, 330, 332. The relevant match was XII5.1 at p.266; other matches were incidental and not relied on.

### E9: locating genus constancy, family `turn996802106`

Queries: `site.stacks.math.columbia.edu genus proper smooth curve locally constant arithmetic genus flat projective`; `site.stacks.math.columbia.edu "Euler characteristic" "proper" "locally constant" flat`.

* `search24`: https://stacks.math.columbia.edu/download/curves.pdf#page=23 — geometric genus definitions.
* `search0`: https://stacks.math.columbia.edu/tag/0BY6 — genus definitions.
* `search25`: https://math.stanford.edu/~vakil/216blog/FOAGjul2724public.pdf#page=717 — flat-family Euler-characteristic snippet, unused.
* `search1`: https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/tag/0BYE — genus mirror snippet.
* `search2`: https://www.math.columbia.edu/~chaoli/docs/AbelianVarieties.html — cohomology/base-change exposition, unused.
* `search3`: https://stacks.math.columbia.edu/tag/0BYE — geometric genus definitions.
* `search4`: https://www.math.columbia.edu/~dejong/courses/schemes-spring-2022.html — suggested tag `0D4J`, later found not to be the desired Euler-characteristic statement.
* `search5`: https://alphabetamath.cc/item/cor-euler-characteristic-locally-constant-flat-proper-family — unverified exposition that pointed to `0B9T`; not relied on as authority.
* `search6`: https://kokunoyumeto.github.io/open-math-courses-public/courses/LG-GAL/compatible-systems-and-global-l-functions.html — unverified exposition, unused.
* `search7`: https://kokunoyumeto.github.io/stacks-zh-hans-cn/en/curves.html — explicitly unofficial AI-integrated snapshot, not relied on.
* `search26`: https://stacks.math.columbia.edu/download/moduli-curves.pdf#page=17 — moduli-of-curves snippet, unused.
* `search27`: https://blog.poormansmath.net/docs/algebraic_stacks.pdf#page=51 — arithmetic genus in families snippet, unused.
* `search8`: https://studyres.com/doc/16854760/my-notes---harvard-mathematics-department — lecture-note mirror snippet, unused.
* `search9`: https://trough.jackmccarthy.org/roadmap/stacks/schemes/36-derived-categories-of-schemes/part-04/index.html — unreviewed formalization index, not relied on.
* `search10`: https://github.com/chris-dare-dev/derived-alg-geo-lean/issues/1683 — unreviewed formalization issue, not relied on.
* `search11`: https://doi.org/10.1090%2Fnoti2335 — arithmetic-curves snippet, unused.
* `search28`: https://digital.ub.uni-paderborn.de/hsx/download/pdf/497309#page=34 — proper-flat Euler-characteristic snippet, unused.
* `search12`: https://kokunoyumeto.github.io/open-math-courses-public/courses/AG-GS/prerequisites/AG-HP/the-picard-functor-and-the-picard-scheme-of-a-curve.html — unverified exposition, unused.
* `search13`: https://www.aimath.org/WWN/modspacecurves/glossary/node2.html — arithmetic-genus glossary, unused.
* `search14`: https://openmaths.org/courses/AG-LCL/specialization-and-tame-ramification.html — unverified exposition including a surface-presentation snippet, not relied on.
* `search29`: https://www.math.ens.psl.eu/~obenoist/refs/Perrin.pdf#page=163 — genus terminology snippet, unused.
* `search15`: https://mclf.readthedocs.io/en/latest/smooth_projective_curves.html — software documentation snippet, unused.
* `search16`: https://www.math.columbia.edu/~dejong/wordpress/?p=1117 — flat/proper blog snippet, unused.
* `search17`: https://www.edgepedia.org/genus-of-a-curve — unverified encyclopedia snippet, unused.
* `search18`: https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/tag/0C2R — model-definition mirror snippet, unused.
* `search19`: https://doi.org/10.1090/noti3280 — moduli-of-curves snippet, unused.
* `search20`: https://riemann.tamnd.com/learn/commutative-algebra/ — unverified exposition, unused.
* `search21`: https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/tag/0FH4 — cycle-theory mirror snippet, unused.
* `search22`: https://centipedia.org/articles/base-change-theorems — unverified encyclopedia snippet, unused.
* `search23`: https://alphabetamath.cc/item/lem-hilbert-relative-regularity-and-base-change — unverified exposition, unused.
* `search30`: https://en.wikipedia.org/wiki/Projective_variety — incidental snippet, unused.
* `search31`: https://en.wikipedia.org/wiki/Arithmetic_genus — incidental snippet, unused.
* `search32`: https://en.wikipedia.org/wiki/Riemann%E2%80%93Roch_theorem — incidental snippet, unused.
* `search33`: https://en.wikipedia.org/wiki/Complete_algebraic_curve — incidental snippet, unused.
* `search34`: https://en.wikipedia.org/wiki/Geometric_genus — incidental snippet, unused.
* `search35`: https://en.wikipedia.org/wiki/Genus%E2%80%93degree_formula — incidental snippet, unused.
* `academia36`: https://arxiv.org/abs/2610.24986 — section-conjecture abstract, irrelevant.
* `youtube37`: https://www.youtube.com/watch?v=xej8yCUnEVU — stacky-curves lecture metadata, irrelevant.
* `academia38`: https://arxiv.org/abs/2501.00809 — genus/initial-ideals abstract, irrelevant.
* `youtube39`: https://www.youtube.com/watch?v=boKHv4AXqwA — genus-four lecture metadata, irrelevant.
* `academia40`: https://arxiv.org/abs/math/0302053 — ribbons abstract, irrelevant.
* `academia41`: https://arxiv.org/abs/2303.05415 — moving-curves abstract, irrelevant.

### E10: final primary checks, family `turn941350397`

* `view0`: opened https://stacks.math.columbia.edu/tag/0B9T ; read entire short page including Lemma 36.32.2 and its proof. Used for Euler-characteristic constancy.
* `view1`: opened https://stacks.math.columbia.edu/tag/0D4J ; read entire short page. It states local constancy of fibre dimension for proper flat finitely presented morphisms, not Euler characteristic. Not used.
* `view2`: opened SGA1 at line 14050; exposed XII4.5–4.6 and XII5.1 with the beginning of its proof, pp.265–268. XII5.1 used.
* `view3`: opened SGA1 at line 3820; exposed the local obstruction/algebraization discussion, III7.1–7.4, and the start of Exposé IV, pp.84–86. III7.3–7.4 used.

### E11: unused Weierstrass search, family `turn296368472`

Query: `site.stacks.math.columbia.edu "Weierstrass" "power series" "division"`.

* `search0`: https://stacks.math.columbia.edu/tag/0AKZ — restricted power-series definitions, unused.
* `search1`: https://leanprover-community.github.io/mathlib4_docs/Mathlib/RingTheory/PowerSeries/WeierstrassPreparation.html — formalized division statements, unused; no formalization was run or claimed.
* `search2`: https://stacks.math.columbia.edu/tag/072T — elliptic-Weierstrass moduli lemma, irrelevant.
* `search3`: https://stacks.math.columbia.edu/tag/05JJ — nonuniversal purity example, unused.
* `search6`: https://www.math.columbia.edu/~scheffelin/chapter_2_notes.pdf#page=8 — rigid-analytic division theorem snippet, unused.
* `search7`: https://www.math.uni-hamburg.debookchap03.pdf#page=6 — division/preparation statements, unused.
* `search8`: https://www.ed.math.lmu.de/m/~wehler/20190530_Stein_Manifolds_script.pdf#page=122 — complex analytic division theorem snippet, unused.
* `search9`: https://www.mathi.uni-heidelberg.de/~freitag/skripten/complexspaces.pdf#page=10 — complex analytic preparation snippet, unused.
* `search4`: https://pmc.ncbi.nlm.nih.gov/articles/PMC3587377/ — formal-series division article excerpt, unused.
* `search5`: https://math.stackexchange.com/questions/4674591/on-the-weierstrass-preparation-theorem-and-weierstrass-division-theorem — question snippet, unused.

### E12: explicitly authorized statement-only amendment

After the mathematical note had been drafted but before freezing, the parent supplied a new statement-only strengthening request and explicitly authorized reading `/workspace/scratch/26bba572f9b0/audit_work/records/p22_statement_only_amendment.md`. I read that file with `cat`. The full 1,301-byte text requested (i) allowing empty P for the first two theorems, outside this child's task, and (ii) allowing disconnected C in the cover theorem, with the same exact bound. No proof material was included. Sections 3, 5, 6, and 7 above were checked and adjusted to treat the finite product of generic function fields and arbitrary permutation actions. The strengthening is proved, not merely assumed.

**Failed or partial access disclosure:** no tool access request was denied. The Harbater chapter open in E3 returned unusable garbled text. The `0D4J` lookup succeeded but was not the theorem sought. Searches exposed numerous unverified secondary snippets; the proof does not rely on their mathematical assertions. No target content was accessed at any time.


## Appendix C. Local-file and collaboration exposure record

The main statement-only input and the authorized statement-only amendment were read. The original input was reread while checking the completed reconstruction. An initial whole-file extraction of the delegated child's frozen cover note was output-truncated; its mathematical body and references were then read in full in a separate extraction. Its complete exposure appendix was incorporated verbatim from the frozen file. The only other local reads were of this reconstructor's own draft and the explicitly named input files for byte/hash verification. Messages to and from the root concerned the assigned statements, permitted amendments, progress, and isolation requirements. No target-content comparison was authorized or performed before freeze. A request to reactivate the completed cover child for an additional algebraic stress check failed with an agent-thread-limit error; no additional agent result was obtained or claimed.


## Appendix D. Final primary-source verification exposures

These calls were made after the initial inventory was assembled, while verifying the exact prime-to-p hypothesis in the group/étale cohomology comparison. Milne (2013), Theorems 14.9 and 14.14, is used as specified in Section 1. Other search hits and neighboring text were incidental. Search queries: site.stacks.math.columbia.edu Cartan Leray spectral sequence etale finite Galois cover group cohomology; site.jmilne.org etale cohomology fundamental group H2 injective spectral sequence.

### p22_search15

- turn916737110search6 — https://www.cimat.mx/~luis/seminarios/Cohomologia-Etale/LEC.pdf#page=96; search-returned text/snippets; Lectures on etale cohomology.
- turn916737110search0 — https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/tag/03QA; search-returned text/snippets; Section 59.54 (03QA): The Leray spectral sequence—The Stacks project.
- turn916737110search7 — https://stacks.math.columbia.edu/download/etale-cohomology.pdf#page=2; search-returned text/snippets; ÉTALE COHOMOLOGY 2.
- turn916737110search8 — https://stacks.math.columbia.edu/download/etale-cohomology.pdf#page=110; search-returned text/snippets; ÉTALE COHOMOLOGY 110.
- turn916737110search1 — https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/tag/0A2M; search-returned text/snippets; Section 59.67 (0A2M): Galois cohomology—The Stacks project.
- turn916737110search2 — https://stacks.math.columbia.edu/tag/0A2M; search-returned text/snippets; Section 59.67 (0A2M): Galois cohomology—The Stacks project.
- turn916737110search3 — https://www.jstor.org/stable/j.ctt1bpmbk1; search-returned text/snippets; Etale Cohomology (PMS-33) | JSTOR.
- turn916737110search9 — https://people.mpim-bonn.mpg.de/scholze/GaloisTop.pdf#page=58; search-returned text/snippets; 58 ROBERT A. KUCHARCZYK AND PETER SCHOLZE.
- turn916737110search4 — https://grothendiecksga.com/read/sga4/en/VIII-8.html; search-returned text/snippets; Exposé VIII · 8. Two spectral sequences for integral morphisms — SGA 4.
- turn916737110search5 — https://grothendiecksga.com/read/sga4/en/V-3.html; search-returned text/snippets; Exposé V · 3. The Cartan-Leray spectral sequence relative to a covering — SGA 4.

### p22_primary_open11

- turn126701244view0 — https://www.jmilne.org/math/CourseNotes/LEC.pdf; retrieved text extraction; Lectures on etale cohomology; open({"ref_id":"https://www.jmilne.org/math/CourseNotes/LEC.pdf","lineno":null}); displayed lines 0–143.

### p22_primary_find6

- turn177746716view0 — https://www.jmilne.org/math/CourseNotes/LEC.pdf; retrieved text extraction; Lectures on etale cohomology; find({"ref_id":"https://www.jmilne.org/math/CourseNotes/LEC.pdf","pattern":"THEOREM 14.9"}); displayed lines 4709–4720, 4970–4979, 5060–5066, 5092–5371, 7421–7426, 10074–10086.
- turn177746716view1 — https://www.jmilne.org/math/CourseNotes/LEC.pdf; retrieved text extraction; Lectures on etale cohomology; find({"ref_id":"https://www.jmilne.org/math/CourseNotes/LEC.pdf","pattern":"REMARK 14.10"}); displayed lines 4627–4635, 4679–4699, 4987–4997.

### p22_primary_open12

- turn351329791view0 — https://www.jmilne.org/math/CourseNotes/LEC.pdf; retrieved text extraction; Lectures on etale cohomology; open({"ref_id":"https://www.jmilne.org/math/CourseNotes/LEC.pdf","lineno":5034}); displayed lines 4970–5251.

