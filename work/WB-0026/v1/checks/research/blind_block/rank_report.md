# Statement-first review: contraction rank and divisorial inertia

**Reviewer:** GPT-6 Astra Pro, `/root/blind_block`; same-model auxiliary agent. Numerical effort was not exposed. No human, different-model, or formal proof-assistant validation is claimed.

**Statement packet:** `return/research/block/BLIND_INERTIA_RANK_STATEMENT.md`, expected SHA-256 `7868d15abbc36f67e2e1dda299734d3b7aacf9805b88f7b93b090eafd97bd67b`.

**Isolation:** This report was derived before opening author rank notes or the updated manuscript. Prior exposure includes the universal theta determinant theorem and both its independent and author proofs, including the post-freeze geometric Hasse-identification corollary. No prior rank argument was read. The full exposure record is in `rank_provenance.md`.

## 1. Verdict and the distinction that matters

**Statements A and B are valid under the hypotheses as stated**, with divisorial inertia understood in its usual strict-henselian sense. No extra specialization hypothesis is needed. Statement B has a short direct proof, and its bound is sharp for every allowed `q,r`.

For Statement A, the conclusion concerns the actual image of inertia at the geometric generic point of the divisor. The proof below does not identify that group with an inertia group of a closed-point transverse curve. Instead it establishes:

\[
\text{generic inertia relation}
\Longrightarrow
\text{vanishing residue differential along }Z
\Longrightarrow
\text{a linear relation in }T_p^*Z.
\]

The contraction rank is the rank of this last differential map, plus one normal direction. This is the precise reason a closed-point contraction computation bounds generic divisorial inertia.

The standard local interpretation of inertia through the fraction field of a strict henselization is recorded in the Stacks Project (2026a, Lemma 58.13.1). The Artin–Schreier equations used below are derived explicitly, rather than assumed to describe a specialized family.

## 2. Elementary facts needed for A

Write `n=b-1` for the rank of the Euler kernel and `d=b-2=n-1`.

### 2.1 The Euler kernel is Frobenius-stable

The defining identity for the symmetric bilinear map gives

\[
M(s)s=s^{[2]}.
\]

Therefore, for the middle-term Frobenius `F(v)=M(s)^t v^{[2]}`,

\[
s^tF(v)=(M(s)s)^t v^{[2]}=(s^tv)^2.
\]

Thus `E=ker(s^t)` is stable, and the induced Frobenius on the quotient line is `z -> z^2`, with coefficient one. In a local frame adapted to `E` and this quotient, the determinant of Frobenius on `E` differs from `D` by a unit. A change of frame `C` replaces a Frobenius matrix `A` by `C^{-1}AC^{[2]}`, whose determinant is `det(C) det(A)`; this changes vanishing orders only by a unit.

### 2.2 At a smooth determinant point the instantaneous corank is one

If `rank M(s)<=b-2`, every entry of `adj M(s)` vanishes. The determinant derivative formula then makes every partial derivative of `D` vanish. Thus at a point where `V(D)` is smooth,

\[
\operatorname{rank}M(s)=b-1.
\]

Choose a nonzero left-kernel vector `alpha`, so `M(s)^t alpha=0`, and write `w=alpha^{[1/2]}`. Perfectness of `k` makes this coefficientwise square root available. Then `F(w)=0`, and

\[
(s^tw)^2=(s^{[2]})^t\alpha
=\alpha^tM(s)s=0.
\]

Hence `w` lies in the Euler kernel. Frobenius on `E_s` has one-dimensional kernel and rank `d`. The assumed stable corank one says that its stable image also has dimension `d`; consequently the stable image is a complement to its kernel, and Frobenius is bijective on that complement.

### 2.3 Fixed vectors on a bijective Frobenius module

A bijective Frobenius-semilinear map on a `d`-dimensional vector space over an algebraically closed field has an `F_2`-space of fixed vectors of dimension `d`, spanning the vector space over `k` (Stacks Project, 2026b, Lemma 59.63.2 and its proof).

For clarity, this can be seen directly. Write the map as `v -> A v^{[2]}` with `A` invertible. After multiplying the fixed equations by `A^{-1}`, they have the form `x_i^2-linear_i(x)=0`. Their coordinate algebra has basis the squarefree monomials, hence dimension `2^d`; their Jacobian is invertible, so there are exactly `2^d` distinct solutions. These form an `F_2`-vector space. An `F_2`-independent set of fixed vectors is also `k`-independent: in a shortest nontrivial `k`-linear relation, normalize one coefficient to one, apply Frobenius, and subtract. Minimality forces all other coefficients to satisfy `a^2=a`, contradicting `F_2`-independence.

## 3. An étale local Frobenius normal form

Fix any closed point `p=[s]` used in the definition of `rho_Z`. Work in an affine projective chart and shrink around `p` so that the divisor is the smooth component `Z` alone. At `p`, choose a fixed basis of the stable part of `E_p`, consisting of `d` vectors.

These vectors lift to Frobenius-fixed sections after an étale neighborhood of `p`. Indeed, in any local frame the equations for a fixed vector are

\[
z-A(z^{[2]})=0,
\]

with the matrix coefficients depending on the base. The Jacobian with respect to `z` is the identity in characteristic two. The solution scheme is therefore étale over the base; taking the branches through the chosen fixed vectors gives the required étale neighborhood and sections. This is an application of the Jacobian criterion for étale morphisms, with no ramified base change (Stacks Project, 2026c, Proposition 59.26.2(3)). Shrink so that the lifted sections remain independent, and denote them `e_1,...,e_d`.

Complete them to a frame `e_0,e_1,...,e_d` of `E`, choosing

\[
e_0(p)=w=\alpha^{[1/2]}.
\]

The local Frobenius has the form

\[
F(e_i)=e_i\quad(1\le i\le d),
\qquad
F(e_0)=t e_0+\sum_{i=1}^d f_i e_i.\tag{3.1}
\]

Its determinant is `t`. Section 2.1 and the simple zero of `D` imply that `t` is a local equation of the smooth divisor, with `dt_p != 0`. The choice of `e_0(p)` in the kernel gives `f_i(p)=0` and `t(p)=0`.

Let `Z'` be the component through the chosen point in this étale neighborhood. It is smooth near the point and maps dominantly and generically étale to `Z`. Passing to this neighborhood does not replace generic inertia by a specialization: the strict henselian trait at the geometric generic point is unchanged up to the usual choices of embeddings, so its image on the pulled-back local system is conjugate to `I_Z`.

## 4. The actual generic inertia is an Artin–Schreier translation group

Take the discrete valuation ring at the generic point of `Z'`, strict henselize it, and denote its fraction field by `K_0`. Its uniformizer is `t` and its residue field is a separable closure of `k(Z')`. In particular, that residue field need not be perfect. This is the field that computes the geometric generic divisorial inertia, not the function field of a closed-point curve.

In the frame (3.1), a Frobenius-fixed vector `z_0e_0+sum z_i e_i` satisfies

\[
z_0=t z_0^2,
\qquad
z_i=z_i^2+f_i z_0^2.
\]

There are two possibilities for `z_0`: zero or `t^{-1}`. With `z_0=0`, the vectors are precisely the constant `F_2`-span of `e_1,...,e_d`. With `z_0=t^{-1}`, choose roots of

\[
y_i^2+y_i=\frac{f_i}{t^2},\qquad 1\le i\le d.\tag{4.1}
\]

All such fixed vectors differ by the same constant stable span. The splitting field is generated by these Artin–Schreier roots. Its Galois group acts as

\[
y_i\longmapsto y_i+u_i,\qquad u_i\in\mathbf F_2.
\]

It identifies with a subspace `L` of `F_2^d`. This is exactly the image of generic inertia on the local system, since we have already passed to the strict henselian trait and the frame is defined there.

The functional on fixed vectors given by `lambda(z)=t z_0` takes values in `F_2`, is nonzero, and has as kernel the stable fixed span. An inertia element acts by `1+u lambda`, with `u` in that span. Therefore `I_Z` is a common-axis elementary abelian shear group, with

\[
r:=\dim_{\mathbf F_2}I_Z=\dim_{\mathbf F_2}L.
\]

The group can be trivial, as allowed in the statement. No assertion about all of global `G` being a shear group has been made.

## 5. Generic inertia relations annihilate residue differentials

Let `C=ann(L)` be the subspace of `F_2^d` consisting of tuples `m=(m_i)` such that `sum m_i u_i=0` for every inertia translation `u`. Its dimension is `d-r`.

For `m in C`, the element `z=sum m_i y_i` is fixed by the local Galois group, hence belongs to `K_0`. Equation (4.1) gives

\[
z^2+z=\frac{f_m}{t^2},
\qquad f_m=\sum_i m_i f_i.\tag{5.1}
\]

The right side has valuation at least `-2`. If `z` has negative valuation, `v(z^2+z)=2v(z)`; therefore `v(z)>=-1`. Put `c=tz`, which belongs to the strict henselian valuation ring. Multiplying (5.1) by `t^2` yields

\[
f_m=c^2+tc.
\]

Reducing along the divisor gives

\[
\overline f_m=\overline c^{\,2}
\quad\text{in }k(Z')^{sep}.\tag{5.2}
\]

Thus `d overline f_m=0` after this separable algebraic residue extension. The natural map on differentials is injective under a separable field extension, so the same differential is already zero in `Omega_{k(Z')/k}`. For a direct explanation, a derivation of a field extends uniquely to a separable algebraic extension by differentiating minimal polynomials with nonzero derivative. This gives injectivity of differentials; it is also covered by the Stacks Project (2026d, Lemma 10.158.4), noting that the algebraically closed base `k` is perfect.

Because `Z'` is smooth near `p`, its sheaf of differentials is locally free. A regular one-form that is zero at the generic point is zero near `p`. Consequently every generic inertia relation gives the closed-point relation

\[
\sum_i m_i\,d(\overline f_i)_p=0
\quad\text{in }T_p^*Z'.\tag{5.3}
\]

The `d-r` independent `F_2`-relations remain independent after extension to `k`. It follows that

\[
\operatorname{rank}_k
\bigl(d(\overline f_1)_p,\ldots,d(\overline f_d)_p\bigr)
\le r.\tag{5.4}
\]

Only the necessary implication (5.2) was used. Vanishing residue differentials need not imply that an Artin–Schreier class is unramified: lower-order pole terms can still ramify. The proof does not assert that false converse.

## 6. The contraction has one extra normal direction

Let `B_alpha` be the scalar contraction in the statement. Since `alpha` is a left-kernel vector of `M(s)`,

\[
B_\alpha s=0.
\]

The matrix is symmetric, so its image is contained in `s^perp`, the Euler-kernel fiber. It therefore gives a linear map

\[
T/ks\longrightarrow E_p
\]

of rank exactly `rank B_alpha`. In the chosen affine projective chart, the tangent space identifies with a complement to `ks` in `T`; this realizes the same map and the same rank.

Consider the derivative at `p` of the section `F(e_0)`. Its value at `p` is zero, so its derivative is independent of changes of output frame. In ambient coordinates it is `M(s)^t e_0(s)^{[2]}`. Differentiating in the direction `delta s` gives

\[
d(F(e_0))_p(\delta s)
=M(\delta s)^t\alpha
=B_\alpha\delta s.\tag{6.1}
\]

There is no derivative contribution from `e_0(s)^{[2]}`, since differentials of squares vanish. A varying output frame likewise contributes nothing because `F(e_0)(p)=0`.

On the other hand, differentiating (3.1), using `t(p)=f_i(p)=0`, gives

\[
d(F(e_0))_p
=dt_p\,e_0(p)+\sum_i df_{i,p}\,e_i(p).\tag{6.2}
\]

The first coordinate `dt_p` is nonzero. Restricting the map (6.2) to its kernel, which is `T_pZ'`, removes exactly one dimension from its image. Thus

\[
\operatorname{rank}_k
\bigl(d(\overline f_1)_p,\ldots,d(\overline f_d)_p\bigr)
=\operatorname{rank}_k(B_\alpha)-1.\tag{6.3}
\]

Combining (5.4) and (6.3) proves, for every closed point admitted in the definition of `rho_Z`,

\[
\dim_{\mathbf F_2}I_Z
\ge\operatorname{rank}_k(B_\alpha)-1.
\]

Taking the maximum proves Statement A.

## 7. What this proof does not identify

The tangent calculation is local at a good closed point, but all relations imposed on it come from the generic inertia field `K_0`. This is the required bridge to global monodromy: `I_Z` is the image of that local Galois group in the given global finite monodromy representation, and the normal form explicitly describes this image.

A transverse restriction can have smaller inertia. For example, in characteristic two the family `y^2+y=z/t^2` has nontrivial inertia at the generic point of `t=0`, since the residue `z` is not a square in the separable closure of `k(z)`. Its restriction to the transverse curve `z=0` is trivial. Thus one cannot replace the generic-inertia calculation by the inertia of that closed-point curve. The proof above instead uses the nonzero residue differential `dz`.

The assumptions used at the decisive places are explicit: a simple smooth determinant zero gives the uniformizer with nonzero differential; stable corank one gives `d` independent fixed stable vectors; the Frobenius equations provide an étale lifting, so generic inertia is not altered; and the residue extension is separable, preserving the needed differentials. No additional specialization theorem is being assumed.

The endpoint `b=2` is included: `d=0`, the fixed local system has rank one and trivial linear group, and the contraction at a good point has rank one. The asserted lower bound is then zero.

## 8. Independent proof of Statement B

### 8.1 Every nonzero `S_h` has rank at least two

Suppose `rank S_h(a,b,c)<=1`. The minor on rows `1,2` and columns `2,3`, using one-based indices, is `b^2`, so `b=0`. The lower principal two-by-two minor then gives `(ha+c)^2=0`, hence `c=ha`. The principal minor on indices `1,3` gives `ac=ha^2=0`. Since `h != 0`, this forces `a=0`, and hence `c=0`. Therefore a nonzero input triple gives rank at least two. The map from triples to `S_h` is injective, as its diagonal records the triple.

### 8.2 A block rank estimate

For any square matrices `Y,Z` of the same size,

\[
\operatorname{rank}
\begin{pmatrix}0&Y\\Y&Z\end{pmatrix}
\ge2\operatorname{rank}Y.\tag{8.1}
\]

Indeed, projection of its image to the first coordinate block has image `im Y`. The part of the image with zero first coordinate contains every `(0,Yu)`, obtained from an input `(u,0)`. These supply another `rank Y` dimensions.

### 8.3 The three cases

Put `X=S_r(A)`, `Y=S_r(B)`, `Z=S_r(C)`, and `W=qX+Z=S_r(qA+C)`.

If `A` and `B` are both nonzero, the principal submatrix on the first two block coordinates is `diag(X,Y)`. Its rank is at least four, so the full matrix has rank at least four.

If `A=0` and `B != 0`, the principal submatrix on the first and third block coordinates is

\[
\begin{pmatrix}0&Y\\Y&Z\end{pmatrix}.
\]

Equation (8.1) and `rank Y>=2` give rank at least four.

Finally suppose `B=0`. The whole matrix is

\[
X\oplus\begin{pmatrix}0&W\\W&Z\end{pmatrix}.
\]

If `W != 0`, then `rank W>=2`, and (8.1) gives the conclusion. If `W=0`, then `Z=qX`; nonzero input and injectivity imply `X != 0`. The matrix is `diag(X,0,qX)`, whose rank is `2 rank X>=4`, since `q != 0`. These cases exhaust all nonzero inputs, proving B.

### 8.4 Sharpness

For every `q,r != 0`, take

\[
A=(1,0,r),\qquad B=0,\qquad C=qA.
\]

Then `S_r(A)=diag(1,0,r)` has rank two and the nine-by-nine matrix is `diag(S_r(A),0,qS_r(A))`, of rank exactly four. Thus the uniform bound cannot be improved.

## 9. Verification scope

Both statements received complete independent proof attempts from the supplied packet. No author rank proof, rank note, or updated manuscript was read before freezing this report. No finite enumeration or numerical rank sample is used to prove B. The ramification bound in A is proved through the actual strict-henselian generic trait and a one-way residue-differential obstruction; it is not inferred from local numerical experimentation.

No defect or missing hypothesis was found under the standard definition of divisorial inertia. Any subsequent comparison with author proofs belongs in a separate post-freeze record.

## References

The Stacks Project Authors. (2026a). *Ramification theory*, Section 58.13, especially Lemma 58.13.1 (Tag 0BSD). https://stacks.math.columbia.edu/tag/0BSD . Opened for the identification of inertia using strict henselization.

The Stacks Project Authors. (2026b). *The Artin–Schreier sequence*, Section 59.63, including Lemma 59.63.2 and its proof (Tag 0A3J). https://stacks.math.columbia.edu/tag/0A3J . Opened for the semilinear fixed-vector fact and the Artin–Schreier framework.

The Stacks Project Authors. (2026c). *Étale morphisms*, Proposition 59.26.2, especially parts (1), (3), (4), and (9) (Tag 03PA). https://stacks.math.columbia.edu/tag/03PA . Opened for the Jacobian criterion and étale-local facts used in lifting fixed sections.

The Stacks Project Authors. (2026d). *Formal smoothness of fields*, Section 10.158, especially Lemma 10.158.4 (Tag 031U). https://stacks.math.columbia.edu/tag/031U . Opened for injectivity of differentials under separable field extension; the derivation argument needed here is also explained in the report.
