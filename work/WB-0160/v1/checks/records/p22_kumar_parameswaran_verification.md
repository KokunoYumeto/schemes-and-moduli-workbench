# Kumar–Parameswaran: qualitative predecessor and v1 formula correction

Verified by `/root/p22_sources` on 7 December 2026 UTC, after root authorized comparison with the frozen reconstruction. This record neither edits that reconstruction nor changes its exposure history. Root independently read the finite-generation chain and reported its acceptance before this record was completed.

## Source and exact edition

Kumar, M., & Parameswaran, A. J. (2015). *Formal orbifolds and orbifold bundles in positive characteristic* (arXiv:1512.03235v1, submitted 10 December 2015). Primary preprint: <https://arxiv.org/pdf/1512.03235v1>. The unversioned PDF endpoint served this same v1. The published work is *International Journal of Mathematics, 30*(12), article 1950067 (2019), <https://doi.org/10.1142/S0129167X19500678>; publisher-deposited Crossref metadata was verified. The published article's mathematical text was **not compared**, so the formula finding below is specifically a **v1 finding**.

Downloaded v1: `tmp/p22_novelty_sources/KumarParameswaran1512v1.pdf`, 243,007 bytes, SHA-256 `068c836fbcf32385e0bbeb058f304ac0492ff6f4374fcde68fa267c3f287a7ea`. Printed page 5 was rendered and actually viewed as `tmp/p22_novelty_sources/KP_Theorem220_p5.png`. The web screenshot service failed, so this local render supplies the visual check. The original source PDF and image remain outside the deliverable tree.

## Complete chain read for the qualitative implication

The base curve is smooth, projective and connected over an algebraically closed field; characteristic is arbitrary. A branch datum assigns finite Galois extensions of completed local fraction fields at finitely many points. No numerical different bound is needed for this qualitative assertion.

The following exact statements and their complete nearest proofs were read where a proof is given:

| Source locator | Printed pages | Role |
|---|---:|---|
| Definition 2.1; Remark 2.4 | 2 | Finite-support local Galois data and the datum associated to a finite cover |
| Definition 2.6(3); Remark 2.7 | 3 | “Essentially étale” means each completed local field lies in the prescribed branch field; Galois closure preserves this property |
| Proposition 2.10; Corollary 2.11 | 3 | Normalized fibre products stay essentially étale and give a directed covering system |
| Lemma 2.12; Corollary 2.13 | 3–4 | Passage from essentially étale covers to étale formal-orbifold covers; a Galois cover gives geometric branch data |
| Proposition 2.14; Example 2.15; Proposition 2.16 | 4 | Normalized fibre products, compositum branch data, and stability under base change |
| Definition 2.25; Proposition 2.26; Remark 2.27 | 7 | Covering-category fundamental group and the usual proper-curve group as the trivial-datum case |
| Definition 2.28; Proposition 2.29 | 7–8 | Geometric data and closure under finite composita |
| Proposition 2.30 | 8 | Maximal geometric datum below any fixed datum, with the same essentially étale covers and fundamental group |
| Corollary 2.39 | 10 | Finite generation of the formal-orbifold fundamental group |
| Proposition 2.42 | 10 | The finite-index/open-subgroup interpretation, also supplied directly by the covering category |

The local field fact used in Propositions 2.10 and 2.14 is that a completed local field of a component of the normalized fibre product is a compositum of the corresponding completed local fields with the embeddings determined by that component. Finite separability makes the tensor product of the completed fraction fields a product of fields; each factor is such a compositum. The complete proof of the separately cited `[Kum, Theorem 3.4]` was not fetched or claimed as independently audited.

The geometric reduction in Proposition 2.30 is especially relevant. Let \(B_f\) be the branch datum of an essentially étale cover \(f\). Set \(Q(x)\) to be the compositum of all \(B_f(x)\) inside \(P(x)\). Because the support is finite and each \(P(x)/K_x\) is finite, a finite selection of covers already realizes this compositum at every point. Each \(B_f\) is geometric by passage to the Galois closure. Normalized fibre products show that their finite compositum is geometric. Thus \(Q\le P\), and the definitions show that \((X,Q)\) and \((X,P)\) have exactly the same essentially étale covers.

A connected finite étale Galois cover \((Y,O)\to(X,Q)\) identifies \(\pi_1(Y)\) with an **open subgroup of finite index**, not merely an abstract subgroup, of \(\pi_1(X,Q)\). This follows from the covering action on a finite geometric fibre; the index is the covering degree. Since \(Y\) is a smooth projective curve, its fundamental group is topologically finitely generated. Lifting a finite generating set of the finite quotient then proves finite generation of \(\pi_1(X,Q)\), hence of \(\pi_1(X,P)\). This is the content used from Corollary 2.39. Its printed phrase “finite rank” is used here only for this finite-generation conclusion; no uniform bound on the ranks of all closed subgroups is asserted.

This proof route uses Proposition 2.30. It does **not** require the separate dominating-data construction of Proposition 2.37, a Harbater–Katz–Gabber realization theorem, or the orbifold Riemann–Hurwitz formula.

## Consequence for prescribed complete local types

Let \(U=X\setminus S\), let \(H\) be any fixed finite group, and prescribe conjugacy classes of continuous homomorphisms \(\tau_x:G_{K_x}\to H\) for \(x\in S\). Set

\[
P(x)=(K_x^{\mathrm{sep}})^{\ker\tau_x}
\]

on the boundary, and take trivial branch data elsewhere. Conjugation of a homomorphism in \(H\) leaves its kernel unchanged, so this datum is well defined by each prescribed local conjugacy class.

A global homomorphism \(\rho:\pi_1(U)\to H\) with those restrictions determines a finite Galois cover with group \(\operatorname{im}\rho\). Its completed local extensions are contained in, in fact agree with the relevant local kernel fields when the restriction has the prescribed kernel, the fields \(P(x)\). Its compactification is therefore an essentially étale cover of \((X,P)\). Consequently \(\rho\) factors through \(\Pi=\pi_1(X,P)\). Conversely, the exact local conjugacy conditions select a subset of the homomorphisms from this quotient.

If \(\Pi\) has \(d_\Pi\) topological generators, then

\[
\#\operatorname{Hom}_{\mathrm{cont}}(\Pi,H)\le |H|^{d_\Pi}<\infty.
\]

Passing to global conjugacy classes cannot increase that number. This is a deduction from the source's covering interpretation and finite generation; it gives **qualitative finiteness for every fixed finite target**, including the fixed linear, projective and semilinear targets of the manuscript. A fixed field character selects a further subset. The source chain does not provide the manuscript's uniform exponent in terms of rank, genus, boundary size and normalized different bounds as the local splitting data vary. This distinction warrants the new introductory credit while leaving the quantitative claim separate.

## M09: Theorem 2.20 in v1 has an incorrect constant

**Observed source statement.** On printed page 5, Theorem 2.20 displays

\[
2g(Y,Q)-2=d\bigl(2g(X,P)-1\bigr)+\deg D.
\]

The actual page image confirms the \(-1\); it is not an OCR error. For the identity map of \(\mathbf P^1\) with trivial branch data, \(d=1\), both genera are zero, and \(D=0\). The printed identity becomes \(-2=-1\). The corrected formula is

\[
\boxed{2g(Y,Q)-2=d\bigl(2g(X,P)-2\bigr)+\deg D.}
\]

The source's own displayed proof begins with the correct classical \(-2\), and its subsequent calculation proves this corrected formula. The finite-generation result cited above does not depend on Theorem 2.20. The target and frozen reconstruction use the usual curve Riemann–Hurwitz theorem from other sources, so this source typo does not change those arguments.

### Direct proof of the correction from the source definitions

Assume the underlying map \(f:Y\to X\) is finite separable of degree \(d\), as in the intended cover setting. For \(y\mapsto x\), write \(K_y=K_{Y,y}\), \(K_x=K_{X,x}\), \(Q_y=Q(y)\), \(P_x=P(x)\), and \(e_y=[K_y:K_x]\). The residue fields are algebraically closed, so there is no residue-degree factor and \(\sum_{y\mapsto x}e_y=d\). Let \(\delta(L/K)\) denote the different exponent normalized in \(L\). Put

\[
A_y=\frac{\delta(Q_y/K_y)}{[Q_y:K_y]},\qquad
B_x=\frac{\delta(P_x/K_x)}{[P_x:K_x]},\qquad
R_y=\frac{\delta(Q_y/P_x)}{[Q_y:K_y]}.
\]

Definitions 2.17 and 2.18 say

\[
2g(Y,Q)=2g(Y)+\sum_y A_y,\quad
2g(X,P)=2g(X)+\sum_x B_x,\quad
\deg D=\sum_y R_y.
\]

Apply different transitivity to the two towers \(Q_y/K_y/K_x\) and \(Q_y/P_x/K_x\). Dividing both expressions for \(\delta(Q_y/K_x)\) by \([Q_y:K_y]\) gives

\[
\delta(K_y/K_x)+A_y
=\frac{\delta(Q_y/K_x)}{[Q_y:K_y]}
=R_y+e_y B_x.
\]

Summing and using the classical separable curve Riemann–Hurwitz formula yields

\[
\begin{aligned}
2g(Y,Q)-2
&=2g(Y)-2+\sum_y A_y\\
&=d(2g(X)-2)+\sum_y\bigl(\delta(K_y/K_x)+A_y\bigr)\\
&=d(2g(X)-2)+d\sum_x B_x+\sum_y R_y\\
&=d(2g(X,P)-2)+\deg D.
\end{aligned}
\]

This proves the repaired statement in the required finite-separable setting. No finding about the published 2019 formula is asserted.
