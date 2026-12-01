# Statement-only packet: integral weak Lefschetz

Prepared by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026, for a checker who has not opened the source proofs or the crystalline audit.

This packet contains mathematical statements and conventions only. It gives the intrinsic existential forms of the counterexample theorems. It does not specify the source's particular construction or ask the checker to certify that named construction. A successful reconstruction of these statements must therefore be recorded separately from verification of that construction and its numerical presentation. No claim of novelty is part of the packet.

## Conventions

Let k be an algebraically closed field of characteristic p greater than zero, and let W=W(k). For a smooth projective k-variety X, write

\[
C^i(X)=H^i_{\mathrm{crys}}(X/W),\qquad
T^i(X)=C^i(X)_{\mathrm{tors}}.
\]

For a W-module M, put M[p]=ker(p:M→M). Every restriction map below is the pullback induced by the indicated closed immersion. The quantifier “every smooth member” refers to all smooth effective Cartier divisors in the indicated complete linear system over k. All the line bundles called very ample are very ample over k. Dimensions of p-torsion killed by p are dimensions over k.

## A. Exact saturation threshold in characteristic two

For every algebraically closed field k of characteristic two, there exist a smooth projective connected surface X and a very ample line bundle A, admitting an embedding X→P^561 given by 562 specified independent global sections of A, such that for every d≥1 and every smooth curve C_d in |A^d|,

\[
\dim_k\ker\bigl(H^1(X,\mathcal O_X)\longrightarrow
H^1(C_d,\mathcal O_{C_d})\bigr)
=\begin{cases}1&d=1,\\0&d\ge2.\end{cases}
\]

The same X and A may be chosen so that, on

\[
Z=X\times\mathbf P^1_k,\qquad
m=591\cdot9^{556}+2,\qquad
B=A\boxtimes\mathcal O_{\mathbf P^1}(m),
\]

B is very ample and the following statements hold for every d≥1 and every smooth Y_d in |B^d|:

1. The map C^2(Z)→C^2(Y_d) is injective.
2. Its cokernel is torsion-free if and only if d≥2.
3. The induced map T^2(Z)→T^2(Y_d) is an isomorphism if and only if d≥2.
4. When d=1,

\[
\dim_k C^2(Y_1)[2]\ge \dim_k C^2(Z)[2]+1.
\]

The source also specifies a finite map of degree 9^556 from this X to another smooth projective surface and four auxiliary section counts. Those construction-specific properties are outside this intrinsic statement packet.

## B. Failure in every positive characteristic

For every prime p and every algebraically closed field k of characteristic p, there exist a smooth projective connected surface X and a very ample line bundle A with

\[
H^1(X,A^{-1})\ne0.
\]

There also exist a smooth projective connected threefold Z and a very ample line bundle B such that every smooth Y in |B| satisfies

\[
\dim_k C^2(Y)[p]>\dim_k C^2(Z)[p].
\]

For these threefolds, restriction T^2(Z)→T^2(Y) is not surjective and coker(C^2(Z)→C^2(Y)) has nonzero torsion.

The packet makes no claim about injectivity of C^2(Z)→C^2(Y) for this all-prime statement. It also makes no exact assertion about the intermediate positive degrees in odd characteristic.

## C. Exact injectivity threshold in characteristic two

For every algebraically closed field k of characteristic two, there exist a smooth projective connected threefold U and a very ample line bundle H with the following properties. For every d≥1 and every smooth Y_d in |H^d|,

\[
C^2(U)\longrightarrow C^2(Y_d)
\quad\text{is injective if and only if }d\ge3.
\]

For d=1 its kernel killed by two has dimension at least 361, and for d=2 its kernel killed by two has dimension at least one. The coherent restriction kernels for the same U,H and the same members have dimensions

\[
\dim_k\ker\bigl(H^1(U,\mathcal O_U)\longrightarrow
H^1(Y_d,\mathcal O_{Y_d})\bigr)
=\begin{cases}
1203&d=1,\\
1&d=2,\\
0&d\ge3.
\end{cases}
\]

This statement does not determine the torsion-free-cokernel threshold or the full crystalline torsion groups for U.

## D. A sufficient positive range for a fixed embedding

Let V⊂P^r_k be a smooth projective variety of dimension n≥2. Castelnuovo–Mumford regularity is measured for this embedding, regarding a coherent sheaf on V as its direct image on P^r. Set

\[
d_{\mathrm{int}}(V)=
\max\bigl(1,\operatorname{reg}(\Omega_V^a):0\le a\le n\bigr).
\]

If d≥d_int(V) and Y in |O_V(d)| is smooth, then C^j(V)→C^j(Y) is an isomorphism for j<n−1. In degree n−1 it is injective with torsion-free cokernel and identifies the full torsion subgroups. Moreover, H^(n−1)(V,O_V)→H^(n−1)(Y,O_Y) is injective whenever

\[
d\ge\max(1,\operatorname{reg}(\omega_V)).
\]

## Required scope of a returned check

Identify which of A–D were actually reconstructed, any external theorem used with its exact hypotheses and locator, and every unresolved step or counterexample found. A proof of the existence of one failure does not establish the universal quantifier over smooth members, an exact degree threshold, or the numerical lower bounds. The packet's preparer has seen the source proofs; only the recipient's unexposed work can count as a new statement-only reconstruction.
