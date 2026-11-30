# Statement-first review: the polynomial bivector obstruction and universal cubic GL8

**Reviewer:** GPT-6 Astra Pro, `/root/blind_block`; same-model auxiliary agent, numerical effort unexposed. No human, different-model, or proof-assistant validation is claimed.

**Packet:** `return/research/block/BLIND_BIVECTOR_FULL_GL8_STATEMENT.md`, SHA-256 `ea0a5584693be446db8f24692596bfdb0be1754e3d2f67cbef84316d71284074`, read at 2026-11-27 07:36:40 UTC.

## 1. Verdict

**Both statements are valid.** The polynomial obstruction admits a complete finite algebraic proof from seven coefficient identities and their direction permutations. A nonzero solution forces a parameter family on which an explicit basis change splits the tensor into three three-dimensional summands, contradicting irreducibility of its determinant.

For the geometric conclusion, a hypothetical invariant alternating form extends over the full projective parameter space. Absolute irreducibility makes it invariant under the theta translations; odd-order averaging then gives precisely the quadratic matrices and vectors in the packet. Statement A eliminates the form. The previously checked transvection classification consequently gives `GL_8(F_2)` for every ordinary principally polarized abelian surface.

The coefficient identities below were derived from a new independent polynomial expansion. No author elimination note, program, certificate, or new proof was read. The universal argument includes the exceptional parameter cases; a generic-rank computation is not being substituted for them.

## 2. Notation and the seven coefficient identities

Use the packet's numbering of the four directions. Rename its twenty `b` coefficients as

\[
u_d=b_{d,0},\qquad v_d=b_{d,d+1},\qquad
w_{de}=b_{d,e+1}\quad(d\ne e).
\]

Let

\[
P(x)=M(x)B(x)M(x)+x^{[2]}C(x)^t+C(x)(x^{[2]})^t.
\]

The hypothesis says that every coefficient of a monomial having any odd exponent in every entry of `P` vanishes. The following identities are particular such coefficients:

\[
u_d+a_d^2v_d=0,\tag{I}
\]

\[
c_d+a_d^2u_d+a_dv_d=0.\tag{II}
\]

For four distinct direction indices `d,e,j,k`, they also give

\[
a_j a_k w_{de}+a_d a_j u_j+a_d a_k u_k=0,\tag{III}
\]

\[
a_d^2w_{de}+a_k^2u_j+a_j^2u_k=0,\tag{IV}
\]

\[
w_{de}+a_k^2w_{jd}+a_j^2w_{kd}=0.\tag{V}
\]

Two further identities needed below are

\[
a_1u_0+a_2a_3u_1+a_2w_{13}
+a_0a_3w_{23}+a_2^2w_{30}+a_0a_2w_{32}=0,\tag{VI}
\]

\[
a_1^2v_0+a_0^2w_{10}+a_3^2w_{13}+a_1^2v_3=0.\tag{VII}
\]

Here (VI) and (VII), as well as the other identities, may be permuted by any permutation of the four direction labels. Indeed `GL_2(F_3)` acts on the four lines through the origin, with kernel `{I,-I}` and image of order 24, hence the full symmetric group. Reindexing the variables by this linear transformation preserves the packet's formulas; changing a direction representative to its negative does not change any `Q`.

For complete reproducibility, the following table gives one explicit coefficient witness for each identity. Subscripts such as `10` denote the vector `(1,0)` in `F_3^2`.

| Identity | Matrix entry | Monomial whose coefficient is the identity |
|---|---|---|
| (I), `d=0` | `(00,10)` | `x_00 x_10 x_20^2` |
| (II), `d=0` | `(00,10)` | `x_10^3 x_20` |
| (III), `(d,e,j,k)=(1,3,0,2)` | `(00,01)` | `x_02 x_20^3` |
| (IV), `(d,e,j,k)=(0,1,2,3)` | `(00,10)` | `x_20^2 x_21 x_22` |
| (V), `(d,e,j,k)=(0,1,2,3)` | `(00,10)` | `x_00 x_10 x_21 x_22` |
| (VI) | `(00,12)` | `x_01 x_12 x_22^2` |
| (VII) | `(00,11)` | `x_01 x_02 x_10 x_12` |

Every listed monomial has an odd exponent, so its coefficient must be zero. Each identity can be checked directly by substituting the packet's `M,B,C` into the indicated entry. The saved independent coefficient generator and a separately constructed symbolic matrix expansion both checked these exact witnesses in characteristic two. Only these identities and symmetry are needed in the proof that follows.

## 3. Zero parameters

If at most one `a_d` is nonzero, choose its direction, or any direction when all are zero. The three cosets of that line partition the nine indices. The tensor has no cross terms between distinct cosets, and sends each coset subspace into its own twisted subspace. Thus `M` is block diagonal with three three-by-three blocks after reordering. Each block has a nonzero determinant: its diagonal squarefree monomial survives the characteristic-two determinant expansion. The degree-nine determinant therefore factors into three nonconstant cubics. This case is excluded by the hypothesis.

Suppose exactly two or three parameters are nonzero. In (III), choose `d,j` with nonzero parameters and `k` with zero parameter. Its remaining terms give `a_d a_j u_j=0`. Every nonzero-parameter index has another such index, so all corresponding `u_j` vanish. Those with zero parameter vanish by (I). Hence every `u_d` is zero. Formula (I) also kills `v_d` whenever `a_d!=0`, and (II) kills all `c_d`.

Now (III) says `w_de=0` whenever the complementary two parameters are nonzero. If there are three nonzero parameters, this kills every `w` involving the zero index; (V) then kills all other `w`.

If there are exactly two nonzero parameters, relabel them `a_0,a_1`. Formula (III) kills `w_23,w_32`, and (V) immediately kills `w_01,w_10`. For a mixed pair, (V) gives, for example,

\[
w_{02}=a_1^2w_{30},\qquad w_{30}=a_1^2w_{23}=0.
\]

Permuting the two nonzero and the two zero labels kills all remaining mixed pairs. Thus all `w` vanish in this case too.

Finally, with `a_0,a_1` nonzero and a zero parameter labeled `a_3`, (VII) gives `a_1^2v_3=0`, since `v_0` and all `w` already vanish. In the two-nonzero case, exchanging the two zero labels also kills the other remaining `v`. Hence **all twenty-four coefficients vanish whenever exactly two or three parameters are nonzero**.

## 4. Four nonzero parameters

Assume all `a_i` are nonzero. Set

\[
\alpha_i=a_i^3,\qquad z_i=a_i u_i,\qquad
K=a_0a_1a_2a_3.
\]

For distinct `d,e,j,k`, (III) solves the off-diagonal coefficients:

\[
w_{de}=\frac{a_d}{a_ja_k}(z_j+z_k).\tag{4.1}
\]

Substitution into (IV) gives, for any three distinct indices `d,j,k`,

\[
(\alpha_d+\alpha_k)z_j
+(\alpha_d+\alpha_j)z_k=0.\tag{4.2}
\]

Substitution into (V) gives

\[
(K+\alpha_j\alpha_k)(z_j+z_k)=0
\quad\text{for every pair }j\ne k.\tag{4.3}
\]

If all `z_i` vanish, then all `u,w,v,c` vanish by (4.1), (I), and (II). It remains to understand a nonzero `z`.

### 4.1 The cubes are not all equal

Suppose `z_j!=0`. If `alpha_j=alpha_d` for some `d!=j`, then (4.2), with each remaining `k`, forces `alpha_k=alpha_j`. This would make all four cubes equal. Thus every nonzero `z_j` has a cube value distinct from the other three.

There cannot be two nonzero coordinates `z_j,z_k`. If they were equal, (4.2) would contradict `alpha_j!=alpha_k`. Otherwise add (4.2) for the two complementary choices `d,e`. It follows that `alpha_d=alpha_e`; the preceding observation forces `z_d=z_e=0`. Applying (4.2) to `(j,k,d)` then gives

\[
(\alpha_j+\alpha_d)z_k=0,
\]

another contradiction. Hence exactly one coordinate, say `z_j`, is nonzero. Equation (4.2) now says that the other three cubes are equal to some `s!=0`.

Equation (4.3), using the pair `j,k`, gives `K=alpha_j s`. But `K^3=alpha_j s^3`. Cubing the preceding equality gives `alpha_j^3s^3=alpha_j s^3`, so `alpha_j^2=1`, and hence `alpha_j=1` in characteristic two. Therefore

\[
\alpha_j=1,\qquad \alpha_i=s\ (i\ne j),\qquad K=s.\tag{4.4}
\]

### 4.2 All four cubes are equal

Write `alpha_i=s`. If `K=s^2`, the identity `K^3=s^4` implies `s^2=1`, so `s=1` and `K=1`. This is again the exceptional family (4.4).

If `K!=s^2`, (4.3) makes all `z_i` equal to a common `z`. By (4.1), every `w` vanishes. If `z!=0`, (VI) reduces to

\[
a_1\frac z{a_0}+a_2a_3\frac z{a_1}=0.
\]

Multiplying by `a_0a_1^2/z` gives `s+K=0`. Cubing and using `K^3=s^4` gives `s=1`, and then `K=1=s^2`, a contradiction. Thus `z=0` in this subcase.

We have proved that **every nonzero solution with four nonzero parameters forces the exceptional family (4.4)**.

## 5. The exceptional family has reducible determinant

Permute directions so that the exceptional index in (4.4) is zero. Write

\[
(a_0,a_1,a_2,a_3)=(u,t,tv,tw),
\]

where `u,v,w` are cube roots of unity and `uvw=1`. Fix a primitive cube root `zeta` and write `u=zeta^p`, `v=zeta^q`, `w=zeta^r`, so `p+q+r=0` in `F_3`.

There is a quadratic form `Q` on `F_3^2` with values

\[
Q(d_0)=p,\quad Q(d_1)=0,\quad Q(d_2)=q,\quad Q(d_3)=r.
\]

For instance take `Q(i,j)=p i^2+(q-p)ij`. The four prescribed values satisfy the required relation because `p+q+r=0`.

Change the basis by `e_s -> zeta^{Q(s)}e_s`. A tensor coefficient on the three distinct points `m,m+d,m-d` of an affine line is multiplied by

\[
\zeta^{Q(m)+Q(m+d)+Q(m-d)}=\zeta^{-Q(d)}.
\]

The diagonal coefficients remain one. Thus this invertible change of basis turns the parameters into

\[
(1,t,t,t).\tag{5.1}
\]

Such an input/output basis change changes the determinant only by a nonzero constant and an invertible linear substitution, so preserves irreducibility.

For (5.1), write the basis as `e_{i,j}`, with `i,j in F_3`. The tensor has the simple convolution form

\[
\beta(e_{i,j},e_{l,k})=c_{jk}\,e_{-i-l,-j-k}^{(2)},
\qquad
c_{jk}=\begin{cases}1&j=k,\\t&j\ne k.\end{cases}
\]

Perform the three-point Fourier change of basis in the first coordinate:

\[
f_{p,j}=\sum_{i\in\mathbf F_3}\zeta^{pi}e_{i,j}.
\]

Directly summing over `i,l` gives

\[
\beta(f_{p,j},f_{q,k})
=\begin{cases}
0&p\ne q,\\
c_{jk}f_{p,-j-k}^{(2)}&p=q.
\end{cases}
\]

Here the sum of three ones is one in characteristic two, and `zeta^{-pr}=zeta^{2pr}` gives the displayed Frobenius twist. Hence the tensor is the direct sum of three three-dimensional tensors, indexed by `p`. Its determinant is a product of their nonzero homogeneous cubic determinants. Explicitly each is of the form

\[
y_0y_1y_2+t^2(y_0^3+y_1^3+y_2^3).
\]

This contradicts the assumed irreducibility of `det M`. Together with Sections 3 and 4 it proves **Statement A in every parameter case**.

## 6. Known inputs for the geometric conclusion

The preceding frozen reports established the following for every ordinary principally polarized abelian surface:

1. The full coherent Hasse polynomial is the irreducible determinant of the tensor in A.
2. Over its complement `W` in `P=P^8`, the relative degree-one system is the Frobenius-fixed local system of the rank-eight Euler kernel `mathcal K=Omega_P^1`.
3. Its monodromy is absolutely irreducible and generated by transvections.
4. The smooth ordinary locus is nonempty, and restriction from `W` to that locus preserves the monodromy image.
5. The finite level-three Heisenberg group acts through translations of the abelian surface, acts on the parameter space by the stated shifts and clocks, and is compatible with the Frobenius module.

These dependencies are recorded with their hashes in the provenance and freeze manifest. No new product assumption is introduced below.

## 7. A hypothetical invariant alternating form extends regularly

Let `V` be the rank-eight `F_2` representation and suppose `G` preserves a nonzero alternating form. Absolute irreducibility implies that its radical is zero and that the space of invariant bilinear forms over `F_2` has dimension one: the ratio of any two nondegenerate forms is an element of `End_G(V)=F_2`. Thus there is a unique nonzero invariant alternating form.

The associated horizontal form on `mathcal K|_W` is a rational section of `Lambda^2 mathcal K^*` on `P`. In a regular local frame for `mathcal K`, let `A` be the matrix of its Frobenius linearization and `J` the alternating matrix of the form. Invariance is

\[
A^t J A=J^{[2]}.
\tag{7.1}
\]

At any divisor, if the smallest valuation of an entry of `J` were `m<0`, the left side would have entries of valuation at least `m`, while the right side would have an entry of valuation `2m<m`. This is impossible. The form has no divisorial poles, and normality extends it to a global section

\[
\omega\in H^0(P,\Lambda^2\mathcal K^*).
\]

It is nonzero because its restriction to `W` is nonzero. Nondegeneracy on the boundary is not needed.

## 8. Theta invariance and an invariant quadratic lift

The theta translations send a parallel invariant `F_2`-form to another such form. By the uniqueness just proved, they fix it. Thus `omega` is invariant under the finite Heisenberg group `H`, of odd order `3^5` (the center acts trivially on the parameter-space bundles).

Write `mathcal E=T tensor O_P(1)`. The dual Euler sequence is

\[
0\to\mathcal O_P\xrightarrow{x}\mathcal E\to\mathcal K^*\to0.
\]

Taking its second exterior power gives

\[
0\to\mathcal K^*\to\Lambda^2\mathcal E
\to\Lambda^2\mathcal K^*\to0.
\]

The dual Euler sequence and the cohomology of projective space give `H^1(P,mathcal K^*)=0`. Hence `omega` lifts to a global section of `Lambda^2 mathcal E`, that is, an alternating nine-by-nine matrix `B(x)` of homogeneous quadratic polynomials. Since `H` has odd order, averaging this lift gives an `H`-invariant lift of the same nonzero form. Its matrix satisfies

\[
B(hx)=hB(x)h^t.
\tag{8.1}
\]

Clock weights in (8.1) require that a monomial `x_kx_l` in entry `(i,j)` have `k+l=i+j`. Its midpoint is therefore `-i-j`, and the only possibilities are precisely the five `Q_e(-i-j)` in the packet. Shift invariance makes the coefficients depend only on `i-j`, and symmetry makes this dependence a function of its unoriented direction. The zero diagonal comes from alternation. Consequently **this invariant lift has exactly the twenty-coefficient shape for B in Statement A**.

The needed line-bundle cohomology is the standard formula in Stacks, Lemma 30.8.1 (Tag 01XS), opened during this review; it applies over the given field in characteristic two.

## 9. Frobenius compatibility gives exactly the packet's vector C

In theta coordinates the Frobenius matrix is symmetric `M`. Compatibility of `omega` says that

\[
M(x)B(x)M(x)+B(x)^{[2]}
\]

restricts to zero on `Lambda^2(F_P^*mathcal K)`. Pull back the dual Euler sequence by Frobenius. The kernel in its exterior-power sequence consists of wedges with the vector `x^[2]`. Therefore there is a global quadratic vector `C(x)` with

\[
M B M+B^{[2]}
=x^{[2]}C^t+C(x^{[2]})^t.
\tag{9.1}
\]

For completeness, the required global lifting follows from

\[
0\to\mathcal O_P\xrightarrow{x^{[2]}}
T^{(2)}\otimes\mathcal O_P(2)
\to F_P^*\mathcal K^*\to0
\]

and `H^1(P,O_P)=0`; there is no rational-lift assumption in (9.1).

The left side is theta invariant. Averaging `C` preserves (9.1), so choose `C` with

\[
C(hx)=h^{[2]}C(x).
\]

The same clock-and-shift calculation gives

\[
C_i=c_*x_i^2+\sum_{e=0}^3c_e x_{i+d_e}x_{i-d_e}.
\]

The term `c_*x^[2]` contributes zero to the right side of (9.1), and may be removed. This gives **exactly** the four-coefficient vector C in Statement A.

Equation (9.1) now says that

\[
M B M+x^{[2]}C^t+C(x^{[2]})^t=B^{[2]}
\]

has every entry in `k[x_i^2]`. Statement A forces `B=0` and `C=0`. But `B` lifts the nonzero form `omega`, a contradiction.

Thus the monodromy preserves **no nonzero alternating form**.

## 10. Universal full image

The frozen cubic report supplies absolute irreducibility and transvection generation in dimension eight. The exact transvection classification previously checked in Kantor and Seress (2001, Theorem 3.6, printed p. 22) says that every proper possibility over `F_2` preserves a nondegenerate alternating form in its specified natural representation. Section 9 excludes all those possibilities. Therefore

\[
G=\operatorname{GL}_8(\mathbf F_2).
\]

The same frozen report proves that restriction to the nonempty smooth ordinary locus preserves the image and identifies the local system there with the quotient by the constant ambient rank-two subsystem. This proves **Statement B**, with no product, isogeny-class, genericity, or finite-base-field hypothesis.

## 11. Exact-computation scope and verification record

The independent generator `bivector_compute.py` expanded the nonsquare coefficients in four translation-orbit representatives of the off-diagonal entries. It produced a 200-by-24 matrix over `F_2[a_0,a_1,a_2,a_3]`, with 120 distinct nonzero equations. Its generic rank is 24. That generic rank was an exploratory check only; it is not the proof of the universal result.

The proof uses seven exact coefficient witnesses, stored in `bivector_seed_certificate.json`. A separate direct symbolic matrix construction and expansion checked every witness, recording seven passes in `bivector_seed_verification.json`. The permutation symmetry, all zero-parameter cases, the nonzero-parameter elimination, the cube-root phase change, and the Fourier factorization are proved explicitly above. Thus no sampled parameter values or unproved rank-drop-locus computation are used.

No author proof, elimination note, program, or coefficient certificate was read before this report was frozen. The prior theta, integrality, inertia, and cubic exposures are disclosed in `bivector_provenance.md`. This is an independent same-model proof review with explicit dependencies, not external human or formal validation.

## References and dependencies

Kantor, W. M., & Seress, Á. (2001). *Black box classical groups*. *Memoirs of the American Mathematical Society, 149*(708). https://doi.org/10.1090/memo/0708 . The precise classification input, Theorem 3.6, printed p. 22, was checked in the earlier frozen group-theory review using the author-hosted primary PDF.

The Stacks Project Authors. (2026). *Cohomology of projective space*, Lemma 30.8.1 (Tag 01XS). https://stacks.math.columbia.edu/tag/01XS . Opened for the exterior-Euler global lifting vanishings used in Sections 8 and 9.

Frozen internal mathematical dependencies: `irreducible_report.md`, `rank_report.md`, and `cubic_report.md`, with exact SHA-256 values in the provenance and freeze manifest. Their published inputs and exposure scopes remain as recorded in those reports.
