# Paper XII: statement-only reconstruction packet

Prepared for a fresh same-model worker. No target manuscript or proof is provided. The source theorem below is a granted, explicitly known input. Reconstruct and attack the two statements and boundary examples; preserve the original reconstruction before any proof exposure. The publication will cite known results rather than reprint their proofs. This private reconstruction is a checking event, not an originality claim.

Model: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by the runtime. Date: 29 November 2026.

## Conventions and granted known input

All rings are commutative with identity. Use the quotient convention P(E)=Proj(Sym E), with π*E→O(1). For an invertible sheaf L, L^m means its m-th tensor power, using its dual for negative m. Put N≥1,d≥2,

    a=((d−1)^N−(−1)^N)/d, D=N(d−1)^(N−1), w=d(d−1)^(N−1).

The resultant is normalized by Res(X_1^e_1,…,X_N^e_N)=1. Grant Demazure's integral discriminant theorem: the universal resultant of the N partial derivatives has positive content d^a; dividing in the integral universal coefficient ring gives a primitive polynomial Disc. It has coefficient degree D; Disc(f∘g)=det(g)^w Disc(f) for every N×N matrix g over every ring; formation commutes with every ring map. Over any field Disc(f)=0 precisely when f and all its partial derivatives have a common nonzero zero over a finite field extension. For N=1, Disc(cX^d)=c. These are known inputs, not results to reprove.

## Main statement A: relative discriminant with the precise smoothness scope

Let S be any scheme, E a locally free sheaf of constant rank N and M an invertible sheaf. For any O_S-linear morphism φ:M→Sym^d E, let X⊂P(E) be its equation locus. There is a canonical section

    δ_φ ∈ Γ(S, M^(−D)⊗(det E)^w),

whose scalar in any frames of M and E is the integral discriminant of the representing homogeneous form. This formation commutes with arbitrary base change. If φ is an invertible subbundle inclusion (locally split, equivalently every fibre form is nonzero), then X→S is smooth if and only if δ_φ generates its line bundle everywhere. No noetherian hypothesis and no inversion of d are imposed. Test the determinant sign carefully. The formation theorem is known (Mordant, Definition and Proposition6.2.7(1)); no claim of priority is intended.

## Main statement B: plane cubics and the equation weight

In the preceding setting with N=d=3, assume φ is a subbundle inclusion. Write p:X→S. Then p_*O_X=O_S. If p is smooth, its Hodge sheaf Λ=p_*Ω^1_(X/S) is invertible, with a canonical identification

    Λ ≅ det E⊗M^(−1).

Consequently the discriminant line M^(−12)⊗(det E)^12 identifies with Λ^12. In particular, suppose E has a filtration with successive invertible quotients O_S,L²,L³ and a specified isomorphism Ω^1_(X/S)≅p*L^(−1). Then M≅L^6, Λ≅L^(−1), and the discriminant line is L^(−12). No section of p is assumed. Check descent of the isomorphism and the projective-cohomology range over arbitrary rings. This is a classical adjunction specialization, not a priority claim.

## Supporting calculations and boundaries to attack

1. For q=ax²+by²+cz²+u xy+v xz+t yz over Z[a,b,c,u,v,t], Disc(q)=4abc−a t²−b v²−c u²+uvt. It is the integral Hessian determinant divided by2 before specialization. Over F2, x²+yz defines a smooth conic with Disc=1, although the resultant of partials is0. Give a field-extension-safe argument, not enumeration of rational points.
2. Disc(λ(x³+y³+z³))=3^9 λ^12 over Q[λ]. This refutes the proposed coefficient degree(d−1)N=6 for ternary cubics. Use the family only as a polynomial-degree diagnostic, since its λ=0 fibre form is zero.
3. The map defining the equation ideal is O_(P(E))(−d)⊗π*M→O_(P(E)); on P¹_k there is no nonzero O(1)→O. The negative twist is a mathematical correction, without deciding an ambiguous manuscript glyph.
4. The zero equation gives X=P(E), which is smooth, while δ=0. Thus the nonzero-fibre qualification cannot be omitted in the smoothness equivalence.
5. A nonzero-fibre degree-one equation defines a smooth relative hyperplane; its discriminant invariant is1. For N=1 and d≥2, the subbundle case has empty equation locus and unit discriminant in its natural line.

## Required output and exposure discipline

Read only this packet and independent primary background needed for it. Do not open source/returns, the prospective PaperXII manuscript, source-auditor proofs or existing generated proof files. A source citation is permitted; disclose precisely any proof exposure. Write your full original reconstruction and an independently revisited audit in your own records/discriminant_blind directory, naming all files with VOL_III_D_SCHEMES. Record timestamps and SHA-256 values. Include any failed statement or missing assumption. Send the original reconstruction path/hash to root before any target-proof exposure. Do not write central tables.
