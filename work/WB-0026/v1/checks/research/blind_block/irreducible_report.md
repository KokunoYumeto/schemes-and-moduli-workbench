# Statement-first proof review: the scalar tensor criterion and cubic-theta Hasse integrality

**Reviewer:** GPT-6 Astra Pro, `/root/blind_block`, same-model auxiliary agent; numerical effort not exposed. No human, different-model, or proof-assistant validation is claimed.

**Packet:** `return/research/block/BLIND_HASSE_IRREDUCIBLE_STATEMENT.md`, SHA-256 `b5df6a61edd184c4370022ef219b4199f286b078e7fc3f99c4fac365c6424e86`, read on 27 November 2026 at 07:10:49 UTC.

**Prior exposure:** This agent has previously proved and then compared the universal theta determinant/component-orbit theorem and the contraction-rank/inertia theorem. It also saw the earlier author geometric Cartier/Euler identification after the theta report was frozen. The new algebraic criterion and the new geometric integrality proof were not read before the present report was frozen. Details and source checks are recorded separately in `irreducible_provenance.md`.

## 1. Verdict

**Both A and B are valid as stated.** The geometric theorem holds for every ordinary principally polarized abelian surface, including products. There is no genericity or indecomposability requirement.

The decisive algebraic observation is that the closed logarithmic differential of a polynomial factor forces a constant matrix into the specified space `C_beta`. The geometric argument verifies that this space is scalar by descending its operators to the simple vector bundle `F_*O(3Theta)`. Global generation of that bundle is established directly below; it is not inferred just from very ampleness of `3Theta`.

The proof of B uses standard published inputs at their exact scope: Mumford's theta-group representation for a separable polarization; the ordinary Frobenius splitting; finite Frobenius duality; and Oda's simplicity theorem for an isogeny, including an inseparable isogeny and its scheme-theoretic kernel. The last point matters here and was checked in the original paper.

## 2. Proof of A

Write `Delta=det M(x)` and `R=M(x)^[2]`, where square brackets mean entrywise squaring. All derivatives below are ordinary polynomial derivatives over `k`.

### 2.1 Nonvanishing and squarefreeness

In the determinant expansion of a symmetric matrix in characteristic two, a permutation and its inverse contribute equal terms. More generally, reversing a cycle of length at least three pairs the contributing terms without changing their monomials. Only permutations consisting of fixed points and transpositions remain. A transposition contributes the square of an off-diagonal linear entry. Therefore

\[
\Delta\equiv x_1\cdots x_n
\pmod{(x_1^2,\ldots,x_n^2)}.\tag{2.1}
\]

In particular, `Delta` is nonzero, homogeneous of degree `n`. If a nonconstant homogeneous polynomial `H` had `H^2` dividing `Delta`, then `H^2` and hence `Delta` would lie in the displayed ideal. This contradicts (2.1). Since factors of a homogeneous polynomial can be taken homogeneous, `Delta` is squarefree.

### 2.2 The adjugate differential identity

Because `M` is symmetric, its adjugate is symmetric. In the determinant derivative formula, off-diagonal entries occur in equal pairs, which cancel. The diagonal assumption consequently gives

\[
\partial_i\Delta=(\operatorname{adj}M)_{ii}.
\]

Take the diagonal entries of

\[
M(\operatorname{adj}M)M=\Delta M.
\]

Again, the symmetric off-diagonal pairs cancel. The result is

\[
R\nabla\Delta=\Delta x.\tag{2.2}
\]

This identity is the same elementary identity previously established in this agent's frozen theta report, now applied to the general matrix in A.

### 2.3 A factor produces a constant matrix

Suppose `Delta=FG` with `F,G` nonconstant homogeneous polynomials. Squarefreeness gives `gcd(F,G)=1`. Equation (2.2) becomes

\[
G R\nabla F+F R\nabla G=FGx.
\]

Thus every coordinate of `R grad F` is divisible by `F`. The quotient has degree one, so there is a constant matrix `A` with

\[
R\nabla F=F A x.\tag{2.3}
\]

Over the rational function field, `R` is invertible. Hence

\[
\frac{\nabla F}{F}=R^{-1}A x.\tag{2.4}
\]

The Jacobian matrix of the left side is symmetric: its `(i,j)` entry is

\[
\frac{F_{ij}}F-\frac{F_iF_j}{F^2}.
\]

All derivatives of `R` and of `R^{-1}` are zero because `R` has squared entries. The Jacobian matrix of the right side is therefore `R^{-1}A`. It follows that

\[
R^{-1}A=A^tR^{-1},\qquad AR=RA^t.\tag{2.5}
\]

### 2.4 This matrix belongs to the prescribed scalar space

The assumptions that `M` is symmetric and `beta` is symmetric in its two inputs imply that its coefficient tensor is symmetric in all three indices. Equivalently, if `C_i` is the matrix of the scalar-valued bilinear form given by the `i`th coordinate of `beta`, then

\[
C_i=M(e_i),\qquad M(x)=\sum_i x_i C_i.
\]

For a constant endomorphism `D`, the defining condition of `C_beta` is exactly

\[
D^t C_i=C_iD\quad\text{for all }i,
\]

or equivalently

\[
D^tM(x)=M(x)D.\tag{2.6}
\]

Let `K=A^[1/2]`, which exists because `k` is perfect. Taking coefficientwise square roots of the polynomial identity (2.5) gives

\[
KM=MK^t.
\]

Thus `D=K^t` satisfies (2.6), and belongs to `C_beta`. The scalar hypothesis forces `A=aI` for some `a in k`.

If `a=0`, (2.3) and invertibility of `R` give `grad F=0`. Over the perfect field `k`, this would make the nonconstant polynomial `F` a square, contradicting squarefreeness. Thus `a!=0`.

Equations (2.2) and (2.4) now imply

\[
\frac{\nabla F}{F}=a\frac{\nabla\Delta}{\Delta},
\qquad
(1+a)G\nabla F=aF\nabla G.
\]

Coprimality and `a!=0` imply `G` divides each partial derivative of `G`. Degree then forces all those derivatives to be zero. Again `G` would be a nonconstant square, a contradiction. No proper factorization exists. This proves A.

## 3. The geometric setup for B

Put `X=A`, `Y=A^(2)`, and let `f:X -> Y` be relative Frobenius. Write

\[
N=\mathcal O_X(\Theta),\quad L=N^3,\quad
N'=N^{(2)},\quad L'=(N')^3.
\]

Then `f^*N'=N^2` and `f^*L'=L^2`. The morphism `f` is finite flat of degree four. Let

\[
\mathcal V=f_*L,\qquad T=H^0(X,L)=H^0(Y,\mathcal V).
\]

The abelian-variety vanishing and Riemann–Roch formulas give `h^0(N)=1`, `h^0(L)=9`, and no higher cohomology for these ample bundles or their algebraically trivial twists. These facts and the separable-polarization theta-group framework are recalled in Mumford (1966, Section 1, pp. 288–297).

The given definition of ordinarity is the one in Sannai and Tanaka (2016, Definition–Proposition 2.1(3)); there it is explicitly equivalent to bijectivity on all `H^i(O_X)` and to Frobenius splitting. Their Lemma 4.5 gives, in the relative formulation,

\[
f_*\mathcal O_X\cong\bigoplus_{j=1}^4 P_j,\qquad
P_j\in\operatorname{Pic}^0(Y).
\tag{3.1}
\]

The summands are distinct line bundles. For ordinary Frobenius this also follows by decomposing the functions on its diagonalizable kernel into characters.

## 4. A direct proof that `f_*L` is globally generated

This is a proof for the exact bundle needed, with no appeal to a characteristic-zero regularity theorem.

Fix a closed point `y in Y` and let `x` be its unique preimage under the radicial map `f`. Choose a variable `P in Pic^0(Y)`, and set

\[
R_P=f^*(N'\otimes P),\qquad
Q_P=N\otimes f^*P^{-1}.
\]

Then `R_P tensor Q_P=L`. By (3.1) and the projection formula,

\[
f_*R_P\cong\bigoplus_{j=1}^4 (N'\otimes P\otimes P_j).
\tag{4.1}
\]

Every summand is a principal-polarization line bundle twisted by a degree-zero line bundle, and has a one-dimensional section space. The condition that its nonzero section vanish at `y` cuts out a proper translated theta divisor in `Pic^0(Y)`. This follows directly from the principal-polarization isomorphism: every such twist is a unique translate of `N'`, and a fixed point is not contained in every translate of its theta divisor.

Likewise `Q_P` is algebraically equivalent to `N` and has one section up to scalar. The condition that this section vanish at `x` is proper closed in the parameter space. Indeed `f^*:Pic^0(Y) -> Pic^0(X)` is a surjective isogeny, and this condition is the inverse image of a proper translated theta divisor.

The irreducible variety `Pic^0(Y)` cannot be covered by these five proper closed subsets. Choose `P` outside their union. The four nonzero theta sections from (4.1) have values forming a basis of `(f_*R_P)_y`. Choose the nonzero section `q` of `Q_P`; it does not vanish at `x`.

The scheme-theoretic Frobenius fiber over `y` is an Artinian local scheme supported at `x`. A section nonzero at its closed point is a unit after trivializing its line bundle. Thus multiplication by `q` gives an isomorphism

\[
R_P|_{f^{-1}(y)}\longrightarrow L|_{f^{-1}(y)}.
\]

Multiplying the four sections just chosen by `q` therefore gives four global sections of `L` whose values form a basis of `(f_*L)_y`. Since this works for every closed `y`, `mathcal V=f_*L` is globally generated.

This argument applies to an ordinary principally polarized surface without distinguishing products from indecomposable surfaces.

## 5. Simplicity at the required inseparable scope

Oda (1971, Theorem 1.2(i), printed p. 45) proves that for an isogeny `g:B -> C` of abelian varieties and a line bundle `J` on `B`, if the polarization map `phi_J` restricts to an isomorphism onto its image on the **scheme-theoretic** kernel of `g`, then

\[
\operatorname{End}(g_*J)=k.
\]

The first part of that theorem has no separability assumption. The additional separability hypothesis appears only in its second part. Section 1 treats arbitrary-dimensional abelian varieties over an algebraically closed field of arbitrary characteristic, despite the elliptic-curve title of the paper.

For the present bundle, `phi_L=3 phi_N` and `phi_N` is an isomorphism. The group scheme `ker f` is killed by two, so multiplication by three is an automorphism on it (indeed it is the identity). Therefore `phi_L` restricts to an isomorphism onto its image on `ker f`. Oda's first part applies and gives

\[
\operatorname{End}_Y(\mathcal V)=k.
\tag{5.1}
\]

In particular, simplicity here is checked on the nonreduced Frobenius kernel; checking only its single geometric point would not suffice.

## 6. Cartier pairing and descent of the scalar operators

Choose invariant volume forms and use finite Frobenius duality to write the Cartier trace as an `O_Y`-linear map

\[
\tau:f_*\mathcal O_X\longrightarrow\mathcal O_Y.
\]

Ordinarity makes its value on the global unit nonzero. Normalize the forms so that `tau(1)=1`. Finite duality identifies the trace pairing with the duality pairing; the Frobenius trace construction is recorded, for example, in Sannai and Tanaka (2016, Remark 4.2).

Multiplication and trace give a perfect symmetric pairing

\[
b:\mathcal V\otimes\mathcal V\longrightarrow L',
\qquad b(u,v)=\tau(uv).
\tag{6.1}
\]

Perfectness can also be read directly from

\[
\mathcal V^*\otimes L'
\cong f_*(L^{-1}\otimes f^*L')
=f_*L=\mathcal V,
\]

where the trivial canonical bundles are used in finite duality. Let `beta` be the corresponding pairing on global sections, valued in `H^0(Y,L')=T^(2)`. The normalization gives

\[
\beta(s,s)=s^{[2]}.
\tag{6.2}
\]

Suppose `D:T -> T` satisfies `beta(Ds,t)=beta(s,Dt)` for all global sections. We show it descends to a bundle endomorphism of `mathcal V`. If a local relation among global sections is `sum a_i s_i=0`, then for any global section `t`,

\[
b\left(\sum_i a_iDs_i,t\right)
=\sum_i a_i b(s_i,Dt)
=b\left(\sum_i a_i s_i,Dt\right)=0.
\]

Global generation and perfectness of (6.1) force `sum a_i D s_i=0`. Thus `D` preserves the kernel of the evaluation map and defines an `O_Y`-linear endomorphism of `mathcal V`. By (5.1) it is scalar, and its induced action on global sections is the same scalar. We have proved

\[
C_\beta=kI.\tag{6.3}
\]

## 7. Why this pairing has the symmetric matrix required in A

Here the level-three theta representation is used, rather than assuming a general bilinear pairing has a symmetric output matrix.

The polarization `L=3Theta` has type `(3,3)`, prime to characteristic two. Mumford's theta-group structure and irreducible representation theorem give a basis `e_r`, indexed by `r in F_3^2`, in which the finite Heisenberg subgroup acts by shifts and clocks:

\[
S_a e_r=e_{r+a},\qquad U_b e_r=\zeta^{b\cdot r}e_r,
\]

where `zeta` is a primitive cube root. The relevant statements are Section 1, Theorem 1 and its corollary, Proposition 3, and Theorem 2 of Mumford (1966); these precede the later exclusion of characteristic two in that paper.

Trace is functorial under translations and bundle isomorphisms, so `beta` is equivariant for this group, with the entrywise Frobenius-twisted representation on `T^(2)`. The clock eigenvalues imply

\[
\beta(e_j,e_l)=a_{j,l}e_{-j-l}^{(2)}.
\]

Indeed the input weight is `j+l` and the output weight is `2r=-r`. Shift equivariance makes `a_{j,l}` depend only on `l-j`; symmetry in the inputs makes this dependence even. Thus there are constants `c_d=c_{-d}`, with `c_0=1` by (6.2), such that the matrix of `beta(x,-)` is

\[
M(x)_{rj}=c_{r-j}x_{-r-j}.\tag{7.1}
\]

It is symmetric in `r,j`, and its diagonal is `x_r`, because `-2r=r` in `F_3^2`. The input symmetry of `beta` was already present in (6.1). All hypotheses of A, including (6.3), are therefore satisfied. Consequently

\[
\Delta(x)=\det M(x)
\]

is an irreducible homogeneous polynomial of degree nine.

## 8. Identification with the full coherent Hasse divisor

This last step must be done over the entire projective space, rather than only over the open set of smooth divisors.

Let `P=P(T)` parametrize lines of sections and let `s` be its universal section. On `X times P` there is the exact sequence

\[
0\longrightarrow L^{-1}\boxtimes\mathcal O_P(-1)
\xrightarrow{s}\mathcal O_{X\times P}
\longrightarrow\mathcal O_{\mathcal C}\longrightarrow0.
\tag{8.1}
\]

Every nonzero section defines an effective Cartier divisor on the integral smooth surface `X`; the family is flat. Serre duality and ample vanishing give `H^0(L^{-1})=H^1(L^{-1})=0` and `H^2(L^{-1})=T^*` after choosing the invariant volume form. Pushing (8.1) forward gives

\[
0\longrightarrow H^1(X,\mathcal O_X)\otimes\mathcal O_P
\longrightarrow\mathcal H
\longrightarrow\mathcal K\longrightarrow0,
\tag{8.2}
\]

where

\[
0\longrightarrow\mathcal K
\longrightarrow T^*\otimes\mathcal O_P(-1)
\xrightarrow{s^t}\mathcal O_P\longrightarrow0.
\tag{8.3}
\]

The last map is surjective at every projective point. Thus `mathcal K` is the rank-eight Euler kernel and `mathcal H` is locally free of rank ten. These sequences and the resulting cohomology description include singular and nonreduced members of the linear system.

The Frobenius on (8.1) is induced, on the left term, by taking the square and then multiplying by `s`. Locally, if the left-hand inclusion is multiplication by `s`, the compatibility is the identity `(s v)^2=s(sv^2)`. Consequently on `H^2(L^{-1})` the semilinear map is

\[
v\longmapsto s\,F_X(v).
\]

By Serre duality and the defining trace adjunction, its transpose is exactly `t -> tau(st)=beta(s,t)`. Therefore the semilinear matrix on the middle term of (8.3) is `M(s)^t`.

The quotient in (8.3) is the `H^2(O_X)` line with its invertible Frobenius; in the chosen normalization its coefficient is one. Equivalently `M(s)s=s^[2]` shows directly that `s^t` intertwines this Frobenius with squaring. The constant rank-two subbundle in (8.2) also has invertible Frobenius, by ordinarity. Determinants in these two exact sequences consequently show that the determinant on the **full** bundle `mathcal H` differs from `det M(s)` by a nonzero constant.

One can also check its degree intrinsically: (8.2) and (8.3) give `det mathcal H=O_P(-9)`, so the determinant of `F_P^* mathcal H -> mathcal H` is a section of `O_P(9)`. It is precisely the degree-nine polynomial above up to a unit.

Hence the scheme-theoretic Hasse divisor in B is `V(Delta)`. Since `Delta` is irreducible, this hypersurface is integral; it is nonempty because its degree is positive and `P=P^8`. Over the algebraically closed field `k`, this integral finite-type hypersurface is geometrically integral. Alternatively all the preceding constructions and hypotheses persist after extending to an algebraically closed overfield, and the same proof again establishes irreducibility there. This proves B.

## 9. Scope and endpoint checks

The algebraic proof is not merely a component-orbit argument: it rules out every proper factor through `C_beta=kI`. It makes no genericity assumption on the coefficients of `M`.

The geometric simplicity input is applied to a rank-four Frobenius pushforward and to its entire scheme-theoretic kernel. The global-generation proof supplies a basis on each length-four Frobenius fiber. The cohomological calculation uses the complete universal Cartier-divisor sequence, so it identifies the determinant scheme on all of `P`; no closure argument from smooth curves is needed.

No product or indecomposable classification is used. No finite computation or specialization is used to prove the universal assertions. The proof does not independently re-prove Oda's published theorem or the standard theta-group theorem; those are precisely identified, primary-source-checked inputs.

No defect or missing hypothesis was found. Author comparison was deliberately deferred until after this independent report and its provenance were frozen.

## References

Mumford, D. (1966). On the equations defining abelian varieties. I. *Inventiones Mathematicae, 1*, 287–354. https://pazuki.perso.math.cnrs.fr/index_fichiers/Mumford66.pdf . Inspected Section 1, including the characteristic scope, basic vanishing/Riemann–Roch facts, theta-group structure, and representation statements on pp. 288–297.

Oda, T. (1971). Vector bundles on an elliptic curve. *Nagoya Mathematical Journal, 43*, 41–72. https://doi.org/10.1017/S0027763000014367 . Inspected the arbitrary-dimensional and arbitrary-characteristic scope on pp. 42–43 and Theorem 1.2(i) on p. 45, including its scheme-theoretic-kernel hypothesis and the distinction from the separability requirement in part (ii).

Sannai, A., & Tanaka, H. (2016). A characterization of ordinary abelian varieties by the Frobenius push-forward of the structure sheaf. *Mathematische Annalen, 366*, 1067–1087. https://doi.org/10.1007/s00208-015-1352-3 . Inspected Definition–Proposition 2.1, Remark 4.2, and Lemma 4.5 for ordinary/Frobenius-split equivalences, trace duality, and the line-bundle decomposition.
