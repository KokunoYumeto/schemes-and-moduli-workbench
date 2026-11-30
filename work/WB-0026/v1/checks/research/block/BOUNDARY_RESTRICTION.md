# Exact Hasse restriction to a cubic slice

Research derivation, 2026-11-27, GPT-6 Astra Pro, `/root/block`; numerical effort not exposed. The complete proofs below are author-visible derivations. They do not prove normal generation, W-irreducibility, or full higher-degree monodromy. No independent reconstruction is claimed.

## 1. Setup and statement

Let k be algebraically closed of characteristic two, let (A,Theta) be an ordinary principally polarized abelian surface, put L=O_A(3Theta), and fix d≥2. Choose smooth ordinary curves D_2,...,D_d in |L| meeting pairwise transversely, with no triple intersections. Put R=D_2+...+D_d and choose its defining section s_R of L^(d−1). Let P=P(H^0(A,L))=P^8, and let B be P with the finitely many points [D_j] removed. For [s]∈B set C_s=(s=0), Y_s=C_s+R and Z_s=C_s∩R. No smoothness of C_s is imposed in this definition.

The universal intersection Z→B is finite flat of degree e=18(d−1). Write E=π_*O_Z. Absolute Frobenius induces a morphism F_B^*E→E, and its determinant is a section δ_R of (det E)^(-1). The analogous intersection with D_j gives a determinant δ_j, initially on P minus [D_j]. Let H_d denote a homogeneous polynomial defining the full coherent Hasse determinant in |L^d|, including singular divisors, and let H_1 be its cubic counterpart.

**Proposition.** Each δ_R extends uniquely to a homogeneous polynomial on P of degree 9(d²−1), up to the choice of determinant-line trivialization, and each δ_j extends with degree 27. With compatible choices, for some constants c,c'∈k^×,

    H_d(s_R s)=c H_1(s) δ_R(s),

    δ_R(s)=c' (∏_{j=2}^d δ_j(s)) (∏_{p∈Sing R} s(p)).

Evaluation s(p) means any nonzero scalar trivialization of L at p. Every fixed node occurs once in the second product. Each δ_j is the Frobenius determinant of the degree-eighteen finite intersection scheme C_s∩D_j; no irreducibility or reducedness of δ_j is asserted. On B, δ_R(s) vanishes exactly when Z_s is nonreduced.

## 2. Proof of the determinant identity and degrees

The divisor R is connected. Ample vanishing and Serre duality on A give H^0(O_R)=k, arithmetic genus g_R=1+9(d−1)², and H^0(O_C)=k for every C∈|L|. A member C contains a component of R only when C=D_j, so the universal intersection over B is a relative effective Cartier divisor on R×B. It is proper with zero-dimensional fibres of fixed length e; the Cartier exact sequence, or its fibrewise Euler characteristic, makes it finite flat.

The union sequence is Frobenius compatible:

    0→O_Y→O_C⊕O_R→O_Z→0.

Its relative cohomology sequence gives vector bundles in a short exact sequence

    0→E/O_B→R^1p_*O_Y→R^1q_*O_C⊕(H^1(O_R)⊗O_B)→0.

Here the map O_B²→E has image the constants, and the unit section makes E/O_B locally free. The curve cohomology bundles are locally free and commute with base change by the divisor sequences on A; their dimensions are constant. Frobenius on O_B is the identity in its unit frame. Frobenius on H^1(O_R) is bijective: the normalization sequence has ordinary component terms and a constant graph term. Taking determinants therefore gives the first asserted identity on B, up to the nonzero fixed determinant from R.

For the degree calculation use the universal restriction sequence on R×B:

    0→O_R(−L)⊠O_B(−1)→O_R⊠O_B→O_Z→0.

Since L has positive degree on every component of R, H^0(O_R(−L))=0. The resulting exact sequence is

    0→O_B→E→H^1(O_R(−L))⊗O_B(−1)→H^1(O_R)⊗O_B→0.

Riemann–Roch on the nodal curve gives

    h^1(O_R(−L))=e+g_R−1=9(d²−1).

Hence det E=O_B(−9(d²−1)). Its Frobenius determinant is a section of O_B(9(d²−1)); because P\B consists of finitely many points of codimension eight, it extends uniquely over P. The same calculation for one cubic gives 18+10−1=27. The first identity extends as a polynomial identity, because both sides have degree 9d² and agree densely. The polynomials are nonzero: a general ordinary C meets R transversely away from its nodes.

For a finite algebra over an algebraically closed field, Frobenius is bijective precisely when that algebra is reduced. This proves the asserted support description.

## 3. Residual-node factors, including their multiplicity

Away from the hyperplanes s(p)=0 for p∈Sing R, normalization identifies Z with the disjoint union of the intersections Z_j=C∩D_j. Thus δ_R and ∏δ_j have the same vanishing order along every prime divisor outside these hyperplanes. It remains to compare their orders at a generic residual-node hyperplane.

At one fixed node p, write R formally as xy=0. Because L is very ample, first jets of sections at p are arbitrary. At the generic point of s(p)=0, the coefficients of x and y in s are both nonzero. Over the completed discrete valuation ring with uniformizer t=s(p), the equation of C can therefore be solved as y=u(t,x)(x−r(t)), after rescaling coordinates, where u is a unit and r(t) has valuation one. The local intersection algebra is

    O[[x]]/(x(x−r(t))) ≅ O[x]/(x²+r(t)x).

In the basis 1,x, its Frobenius determinant is r(t), of valuation one. The two normalized branches each give the rank-one algebra O, with unit Frobenius determinant. Contributions supported away from p are identical on the two sides and cancel in the valuation comparison. This argument does not require that those other contributions be invertible. Distinct residual nodes give distinct hyperplanes because L is very ample.

Consequently the divisor of δ_R differs from that of ∏δ_j by the sum of all residual-node hyperplanes, each with multiplicity one. There are 18 binom(d−1,2) such nodes, and

    27(d−1)+18 binom(d−1,2)=9(d²−1).

The quotient of the two homogeneous expressions has zero divisor and degree zero on projective space, so it is a nonzero constant. This proves the second identity.

For comparison with classical discriminants, the trace-discriminant of any generically etale finite algebra E in characteristic two is the square of its Frobenius determinant. On a splitting cover let A be the matrix of evaluations of a chosen basis. Frobenius has matrix A^(-1)A^[2], while the trace pairing has matrix A^t A. Their determinants are det A and (det A)². Equality over the generic point extends over the integral base. This explains the term half-discriminant without imposing a separability or simple-tangency claim on the branch locus.

## 4. Every higher-degree Hasse component meets smooth members

**Lemma.** For d≥2, every irreducible component of the full coherent Hasse divisor of |L^d| contains a dense open subset of smooth curves.

Proof. Very ampleness makes H^0(A,L^d)⊗O_A→J^1(L^d) surjective, where the first-jet bundle has rank three. The pairs (p,[s]) with the first jet of s vanishing at p form the projective bundle of its kernel over A. This incidence is irreducible, and its proper image is exactly the locus S of singular divisors. Thus S is irreducible; it may have codimension greater than one. Our ordinary nodal union of d smooth ordinary cubics is in S and outside the Hasse divisor, since Frobenius is bijective on both its normalization and graph terms. Therefore S is not contained in the Hasse divisor. If a Hasse hypersurface component were contained in S, dimension would force S to be that same hypersurface, a contradiction. The smooth locus consequently meets each component in a dense open subset.

This lemma does not connect distinct Hasse components. The slice identities identify the uncontrolled finite-intersection and node-collision factors; they do not show that their global inertia belongs to the normal closure of a cubic GL8 block.
