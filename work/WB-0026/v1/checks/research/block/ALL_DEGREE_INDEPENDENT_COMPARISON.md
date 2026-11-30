# Whole-proof comparison after the independent all-degree freeze

**Checker:** GPT-6 Astra Pro, `/root/block`; numerical effort not surfaced. This is a targeted reading of a separately frozen same-model reconstruction, not a new independent reconstruction by this checker. No human or different-model validation is claimed.

**Frozen source:** `research/blind_all_degree/report.md`, 457 lines, SHA256 `0cc68b2011d714c1755d4730481606c7db340e59a2d83dbdc27d88ca4ec16398`, frozen at 2026-11-27 09:34:32 UTC. The complete report, 57-line exposure record, 35-line attempts record, and freeze manifest were read after that freeze. All manifest hashes and the input-packet hash were verified. The frozen files were not edited.

## Scope and verdict

The reconstruction proves exactly the target all-degree full coherent Hasse-integrality theorem, for every ordinary principally polarized abelian surface in characteristic two and every d >= 1. It includes singular and nonreduced members of the universal linear system. No defect was found in any part of the proof.

The exposure record discloses prior independent work on the cubic and group inputs and subsequent comparisons with older author proofs. It explicitly excludes exposure to the present higher-degree author argument before the freeze. Thus the correct description is a separate statement-first same-model reconstruction with disclosed prior related exposure, not an entirely unfamiliar or different-model proof.

## Coherent setup and boundary

The universal divisor sequence gives constant h0 = 1 and h1 = 9d² + 1 for every divisor and identifies the relative bundle with the Euler kernel. The determinant line has the stated degree 9d². A nodal union of ordinary cubics supplies nonvanishing before irreducibility is used.

The common-component locus in P1 × Pb has codimension at least two: for each fixed first divisor, vanishing on one of its finitely many support components imposes at least two independent conditions on the other very ample series. The finite intersection on its complement is flat, as a relative zero-dimensional complete intersection in a smooth surface over a regular base. The determinant equality therefore extends uniquely across the omitted locus.

The incidence s(p) = t(p) = 0 and ds wedge dt = 0 is irreducible: first jets are surjective, and its only equation after the values are imposed is the irreducible determinant of an arbitrary 2 × 2 matrix. It has the stated dimension, and the finite-intersection open makes its projection generically finite. The resulting prime tangency divisor dominates both projective factors.

## The independent simple-tangency argument

The restricted cubic series W has dimension eight, is subcanonical on a genus-ten curve, and annihilates the Frobenius-stable ambient cohomology. Cartier/Frobenius adjunction therefore makes W Cartier-stable. Ordinarity makes Cartier bijective on W.

A fixed basis for Cartier exists by the finite étale fixed-vector equations and induction with Artin–Schreier lifts. With a separating parameter, its coordinate vector f satisfies D1 f = f^[2]. The tangent line is span(f, f^[2]). If f, f^[2], f^[4] were generically dependent, that line would be Frobenius-stable and hence constant in the finite rational Grassmannian, contrary to nondegeneracy. Its intersection with its Frobenius square therefore recovers f^[2], so distinct coincident tangent-line pairs occur only finitely often.

The Hasse-derivative identity D3 f = f^[4], together with D1 D2 = D3, excludes generic containment of D2 f in the tangent line. Thus generic contact is two. The report correctly uses Hasse derivatives here, not an ordinary second derivative.

A common point of all tangent lines would give a seven-dimensional projected system whose ratios are squares. Removing its fixed divisor and taking square roots yields a line bundle of degree at most nine with at least seven sections. Riemann–Roch gives at least seven sections of its canonical complement. The multiplication/Hopf dimension inequality then forces at least thirteen canonical sections on a genus-ten curve, a contradiction. The projective-dimension proof of that inequality is valid over the algebraically closed ground field.

The final incidence count distinguishes skew, intersecting distinct, and coincident pairs of tangent lines. In each case the space of hyperplanes with two contacts has dimension at most five, whereas the tangent-hyperplane incidence has dimension six. Exceptional osculating points form a finite set and also contribute dimension at most five. Consequently the claimed section has exactly one double zero and all other zeros simple. This supplies the same basic contact fact as the author's translate construction by a different argument.

## Multiplicity and bidegrees

At the unique double point, the chosen variation has local equation z(zv + u w), with v(0)w(0) nonzero. In the associated rank-two algebra, Frobenius has determinant a(u), with a simple zero. The report correctly distinguishes this determinant from its square, the ordinary quadratic discriminant in characteristic two.

The Mayer–Vietoris sequence uses the quotient of the finite algebra by the constant unit line. That line remains a subbundle even though the intersection degree is even; no division by that degree is used. The determinant identity is therefore literal on the full coherent family, and the tangency factor has bidegree (9b(b+2), 9(2b+1)).

For b >= 2, the three pullback factors have distinct prime supports and multiplicity one. A homogeneous factor of the global Hasse polynomial pulls back nontrivially with equal bidegrees. The equality 9(epsilon-delta) = 9b²(eta-delta), with all exponents zero or one, forces either the empty or full subset. This proves irreducibility and reducedness inductively once d = 2 is settled.

## The degree-two four-block argument

For L2 = F* N, the ordinary Frobenius torsor splits F_*O into four distinct character line bundles. Cartier multiplication pairs only matching characters. Its thirty-six columns consequently split into four groups of nine, and scaling each corresponding section summand gives multidegree (9,9,9,9). This is multihomogeneity of the determinant, not an asserted block factorization of its output matrix.

The connected scaling torus fixes each irreducible factor. Boundary bidegrees leave only a possible unique degree-nine factor and its degree-twenty-seven complement. Ordinary geometric two-torsion translations preserve L2 and permute the four summands regularly: Frobenius is bijective on geometric points, and the odd principal multiplier of N identifies their images with the four dual Verschiebung characters. Choices of line-bundle lifts contribute only scalar maps within summands and do not change this permutation. The unique degree-nine factor must therefore have four equal multidegrees, making its degree divisible by four, a contradiction.

This argument uses an ordinary reduced translation group and a reduced scaling torus. It does not require a claim that pointwise invariance under geometric points automatically gives stability under a connected nonreduced theta group scheme.

## Comparison with the integrated author proof

Both proofs reconstruct the full coherent determinant and its finite-intersection contribution, and prove characteristic-two multiplicity one. The author proof restricts to a fixed residual union of cubics, then joins three global incidence types by algebraically twisted regroupings at stable-loss-one points. It treats indecomposable and product polarizations separately and proves an ordinary-nodal strengthening of the earlier contact lemma.

The independent proof instead varies both factors of a (1,b) boundary, uses unequal bidegrees for d >= 3, and solves d = 2 by the four-block torus and ordinary two-torsion. It does not rely on the author's three-type joins, conductor calculation, product (2,2) curve, or the parent's nonreduced theta-factor argument. This provides a separate route to the same theorem.

The current manuscript retains its already checked complete proof; the frozen alternate proof remains available in the research record. The all-degree geometric and arithmetic image synthesis has a separate complete targeted proof check, and its inherited invariant calculation is explicitly credited to Paper19. The independent reconstruction recorded here is for Hasse integrality, not a claim of a new statement-only reconstruction of that final image synthesis.
