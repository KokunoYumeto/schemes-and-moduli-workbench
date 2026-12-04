# Whole-paper proof audit

Review date: 3 December 2026. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode. Locators below refer to the unchanged numbered statements in the proposed version 2. Permanent labels are in `VERDICTS.tsv`.

## 1. Theorem 1: the natural cohomological hypothesis

**Complete proof of the strengthened hypothesis reduction.** A compact connected complex threefold is a closed connected oriented real six-manifold. Its Betti numbers satisfy b₀=b₆=1, b₅=b₁ and b₄=b₂. Hence b₂=0 gives

e(X)=2−2b₁(X)−b₃(X).

Cup product in degree three is alternating and nondegenerate over Q. Thus b₃ is even. If e(X)>0, both nonnegative integers b₁ and b₃/2 must vanish; consequently e(X)=2. This gives precisely the rational homology of S⁶. It does not imply integral H²=0, and the revised proof never claims that implication.

The case a=3 is excluded by the positive second Betti number of a Moishezon manifold. CDP20 Theorem 2.1 applies under b₂=0 to a nonholomorphic nonconstant meromorphic map to P¹ and gives c₃=e=0. As in that paper's discussion immediately after Theorem 2.1 and the proof of Corollary 2.3, this excludes a=2 and a=1 with nonholomorphic algebraic reduction. The surviving reduction is a holomorphic map to a smooth curve with connected fibres. The degree-one Leray edge injection makes that curve have genus zero, since b₁(X)=0.

S6 II Proposition 6.18, under the rational b₁=b₂=0 hypotheses of Proposition 6.1 (`cdp:st:C.3.1`), supplies a very general torus or primary/secondary Hopf fibre. In its torus branch every smooth fibre is a torus. For exclusion of the other branch, very general Hopf fibres suffice; their first Betti number is one, and Ehresmann's theorem gives the same first Betti number on every smooth fibre. Thus the proof does not silently replace a very-general classification by a classification at every parameter.

### The component count, equation (1)

Choose a nonempty finite set Δ containing all critical values; let s=|Δ|, Y=f⁻¹(Δ), and let r be the number of irreducible surface components of Y. Each component carries its complex fundamental class, while its singular locus and its intersections with other components have smaller real dimension. Therefore b₄(Y)=r. The exact sequence for (X,Y), together with rational H⁴(X)=H⁵(X)=0 and Poincaré–Alexander duality, gives b₁(X\Y)=r.

The base P¹\Δ has the homotopy type of a graph with s−1 loops. The degree-one Leray–Serre sequence of the proper smooth bundle over that base is

0 → H¹(P¹\Δ,Q) → H¹(X\Y,Q) → H¹(F,Q)^π₁ → 0.

There is no degree-two base group to receive a transgression. Consequently

r=s−1+dim H¹(F,Q)^π₁.

On the Hopf branch b₁(F)=1, so r≤s. Every omitted fibre is nonempty and contributes at least one component, giving r≥s. Hence each omitted fibre has one component; the smooth connected fibres outside Δ are irreducible as well. This is a rational calculation. The stronger integral coinvariant-freeness conclusion of S6 II Proposition 5.1 is neither needed nor asserted.

### Anticanonical sections and exclusion of Hopf fibres

For a primary Hopf surface in diagonal normal form γ(x,y)=(αx,βy), the bivector xy ∂x∧∂y is invariant. For the resonant form γ(x,y)=(αx+λyᵐ,βy), α=βᵐ, the bivector yᵐ⁺¹ ∂x∧∂y is invariant, since the determinant αβ equals βᵐ⁺¹. These give nonzero sections of K⁻¹. A secondary Hopf surface is a finite quotient; multiplying the translates of a nonzero section gives a nonzero invariant section of a positive anticanonical power, which descends.

The very general Hopf parameters form an uncountable set. Positive exponents k form a countable set, so some fixed k has a section on uncountably many fibres. For that k, proper semicontinuity gives a closed analytic nonvanishing locus on the connected smooth base. A proper analytic subset of a Riemann surface is discrete and countable; the locus must therefore be the whole smooth base. The direct image f_*K_X^(-k) has positive rank and is torsion-free; a sufficiently positive twist on P¹ has a nonzero global section.

That section has zeros on the general Hopf fibre. Otherwise it would trivialize K_F^(-k), which would also trivialize K_F^k and contradict κ(F)=−∞. Its zero divisor consequently has a horizontal component. Proposition 6, checked below, then gives e(X)≤0, a contradiction.

Finally, a horizontal hypersurface in the torus branch restricts to a nonzero effective divisor D on a smooth torus fibre. Its rational Chern class vanishes because H²(X,Q)=0. If ω is a Kähler form on the torus, ∫_Dω is strictly positive, whereas its cohomological expression ⟨c₁(O(D))∪[ω],[F]⟩ is zero. This excludes every horizontal hypersurface. Integral vanishing is unnecessary at this last step as well.

**Disposition:** the posted theorem is valid, and the revision proves the strictly less restrictive hypothesis b₂=0. A separate worker checked this reduction and every place where integral torsion might have entered.

## 2. Lemma 5 and Proposition 6: the horizontal divisor argument

Lemma 5 concerns an irreducible reduced compact surface, not necessarily normal. The spaces H⁰(V(−nD)) embed in the finite-dimensional H⁰(V) and decrease, hence eventually stabilize. A stabilized section belongs at a point of D to every power of the proper principal Cartier ideal times a finite free module. Krull intersection in the analytic local ring makes its germ zero. Vanishing on a nonempty open subset forces the section to vanish on the irreducible reduced space. The same argument applies to a connected complex manifold. The use of reducedness and irreducibility is substantive; it is not an assertion about an arbitrary disconnected or nonreduced support.

For Proposition 6, f has connected irreducible-support fibres F_t=m_tS_t. A horizontal prime H meets each S_t and contains none of its branches: otherwise its restriction would vanish on an open subset of the irreducible normalization and then on all of S_t. Thus H|S_t is a nonzero effective Cartier divisor. The filtration of O_(m_tS_t) has successive quotients O_X(−jS_t)|S_t. Lemma 5, applied to each quotient twisted by V, gives H⁰(F_t,V(−nH)|F_t)=0 for large n depending on t.

Multiplication by the equation of H is injective on the full fibre: a Cartier fibre of a smooth threefold is Cohen–Macaulay, and the equation avoids all its associated components. The nonvanishing loci in P¹ therefore decrease with n. They are closed by proper semicontinuity and their intersection is empty. Compactness supplies a single n with vanishing for all fibres. The map to the smooth curve is flat, since its local rings are torsion-free over the parameter DVR. Each fibre is Gorenstein with dualizing line K_X restricted to the fibre, up to a constant one-dimensional factor.

Apply the vanishing to Ω¹_X⊗K_X. Serre duality on the full Gorenstein fibre gives H²(F_t,T_X(nH)|F_t)=0. Cohomology and base change imply R²f_*T_X(nH)=0. The remaining possible contribution to H² after a base twist is H¹(P¹,R¹f_*T_X(nH)(a)), which vanishes for sufficiently large a. There is no H³ contribution. Lemma 5 on X independently provides H⁰(X,T_X(−n′H))=0 for sufficiently large n′.

**Complete torsion correction.** Since b₂=0, c₁(O(H)) and c₁(f*O(1)) are torsion. Choose n above the uniform threshold and divisible by the order of the first class; the preceding multiplication argument ensures vanishing for every larger n. For that chosen n, choose a above the Leray/Serre threshold and divisible by the order of the second class. Choose n′ similarly large and divisible by the first order. Then M₊=O(nH)⊗f*O(a) and M₋=O(−n′H) both have integral first Chern class zero and lie in Pic⁰(X). This order of choice is necessary: replacing an already chosen pair by arbitrary powers would not itself preserve the asserted cohomology vanishing.

The jumping loci for H⁰, H² and H³ of T_X⊗L are proper closed analytic subsets of the connected complex Lie group Pic⁰(X): M₋ witnesses properness for H⁰, and M₊ for H²,H³. One can equivalently join chosen logarithmic classes of M₋ and M₊ by an affine complex line in H¹(O_X), exponentiate their Čech cocycles, and apply the finite-complex semicontinuity theorem on that line. A finite union of proper analytic subsets cannot fill it. Hence a single L has all three groups zero, and χ(T_X⊗L)=−h¹≤0.

From the formal Chern roots, the degree-six term of ch(T_X)td(X) is c₁³/2−19c₁c₂/24+c₃/2. Poincaré duality gives H⁴(X,Q)=0 from b₂=0, so only c₃/2 remains. Therefore χ(T_X⊗L)=e(X)/2, proving Proposition 6. The numerical program independently expands the characteristic series; it does not merely substitute the printed formula.

Remark 7 follows under its weaker assumptions by contradiction: if its Euler number were positive, the Betti reduction of Theorem 1 would apply and the same Hopf argument would contradict Proposition 6. No unconditional rational-homology-sphere claim is made when e≤0.

## 3. Lemma 8: the stronger fixed-point statement

**Complete proof.** Let E be a compact connected complex torus acting holomorphically on a connected reduced complex space U. The common fixed locus is closed. At a fixed point p, choose a neighbourhood W that embeds holomorphically as a closed analytic subspace of an open subset of Cⁿ. For every e∈E, continuity at (e,p) gives product neighbourhoods mapped into W. Finitely many of the first factors cover E, by compactness; intersect the corresponding neighbourhoods of p to obtain V with E·V⊂W. For x∈V, every coordinate of the orbit map E→W is a holomorphic function on the compact connected complex manifold E, hence is constant. Thus every point of V is fixed. The fixed locus is open and closed, so equals U. On a reduced complex space, holomorphic maps agreeing pointwise agree as maps. The action is trivial.

This proof requires neither normality nor a smooth fixed point. It also supplies the precise uniform-neighbourhood step that an informal appeal to local coordinates would omit. The old linearization citation is replaced by the proof itself.

**Controls.** C* acts nontrivially on C by scaling and fixes zero, so compactness cannot be dropped. The finite compact group {1,−1} does the same, so connectedness of the acting group cannot be dropped in a broader compact-group formulation. On the disjoint union of an elliptic curve and an isolated point, the elliptic curve can act by translations on itself and trivially on the point, showing why connectedness of U matters. These controls do not purport to decide whether reducedness could be weakened.

## 4. Theorem 2: every step of the moving-base proof

1. Algebraic reduction is intrinsic to the meromorphic function field, so every automorphism induces a base automorphism and f is equivariant. A connected group fixes individually the finite set of critical values. In the fibrewise case its restrictions belong to Aut⁰ of a torus, which consists of translations. Every commutator is consequently the identity on the smooth dense locus, and hence on X. This proves case (a).

2. A nontrivial connected subgroup of PGL₂ cannot fix three points. No critical value would give e(X)=e(P¹)e(F)=0. One critical value would make the smooth base simply connected, so the rational torus monodromy would be trivial and S6 II Proposition 21.3 would give e≤0. Thus there are exactly two critical values. In coordinates 0,∞ the image is all C*: its nonzero Lie algebra is the one-dimensional Lie algebra of the stabilizer, and the connected analytic image is open and hence equal to that stabilizer. Choose a global vector field V mapping to t∂t.

3. Completeness on compact X gives its holomorphic C-flow. Transport along the universal cover s↦eˢ trivializes the smooth family. The return map exp(2πiV) is affine on the reference torus C²/Λ; only its linear part A acts on translation vector fields and the lattice. Formula (1) gives at least one rational invariant, since the two critical fibres contribute at least two components. Dual invariants and homology coinvariants have the same dimension, which is also the kernel dimension of T−1 for one monodromy matrix. Thus A fixes a nonzero lattice vector λ.

4. A=1 is excluded by the same sign theorem. Hence ker(A−1) is one complex dimension. Its underlying real plane is the kernel of an integral matrix, so its lattice intersection has rank two. This constructs a compact elliptic subtorus E. Transporting λ by the V-flow gives a single-valued vertical field w on the smooth locus with fixed common periods Λ∩Cλ. This verifies compactness of the acting subgroup; it is stronger than merely having a nonzero invariant tangent vector.

5. The sheaf Ecal=f_*T_(X/P¹) is torsion-free on the smooth base curve, thus a rank-two vector bundle. Its global sections are exactly global vertical vector fields. The O-linear return operator and logarithmic connection ∇=[V,·] commute. The kernel Ecal₁ of the return operator minus one is a saturated line subbundle: its quotient embeds in Ecal, so is torsion-free. Near zero, if ε generates that line and w=hε, the equation t h′=−g h with g holomorphic gives h=t^(-m) times a holomorphic unit, with integer m. This follows by integrating (g−g(0))/t and using single-valuedness of h. The analogous calculation at infinity gives deg Ecal₁=−m₀−m∞.

6. If m₀<0, w extends holomorphically over the central fibre and vanishes on it. It is complete on the inverse image of a disc because it is tangent to compact fibres. Its lattice periods are the identity on a dense open subset and therefore on the whole connected inverse image. The compact elliptic group therefore acts and fixes the entire central fibre, contradicting Lemma 8. The argument at infinity is identical. If both orders are zero, the elliptic action extends over all X. A dense real one-parameter subgroup of the elliptic group has a generating vector field whose zero set is exactly the common fixed locus. If there were no fixed point, that real field would be nowhere zero, contradicting e(X)=2 by Poincaré–Hopf. Hence m₀,m∞≥0 and their sum is positive, so deg Ecal₁<0.

7. In the nontrivial unipotent case, the square of the return operator minus one vanishes globally because it vanishes on the dense smooth locus. That operator embeds Ecal/Ecal₁ into Ecal₁. Its line-bundle degree is therefore at most deg Ecal₁<0. Both line bundles have no sections, so H⁰(Ecal)=0.

8. Otherwise A has eigenvalues 1 and b≠1. The integral real characteristic polynomial has roots 1,1,b,b̄. The determinant is positive because A is complex linear, and is ±1 because the lattice map is integral invertible; therefore bb̄=1. The remaining quadratic is integral, so b+b̄ is an integer in [−2,2]. The nontrivial possibilities give precisely orders 2,3,4,6. The two constant eigenvalues provide global projectors and split Ecal into eigenline bundles.

9. Choose p with exp(2πip)=b⁻¹. The field u_p(eˢ)=e^(ps)exp(sV)_*u is single-valued and satisfies ∇u_p=p u_p. The same regular-singular calculation gives local generators with nonintegral rational weights p₀ and −p∞ and degree −p₀−p∞. If p₀<0, normalize the root base change f(x)=ζᴺ. Its punctured part is a connected torus bundle; the hypersurface has no vertical irreducible component, so that part is dense and its normalization is connected. The complete fibrewise flow of u_(p₀) lifts to the normalization. Multiplying its time parameter by ζ^q, q=−Np₀>0, gives another holomorphic additive action, because ζ is flow-invariant. It is trivial on the central fibre and agrees with the unweighted translation by u off that fibre.

10. The plane Cu is the kernel of the integral operator T²−(b+b̄)T+1; the operator is nonzero on the 1-eigenspace. Thus Λ∩Cu has rank two. Its periods act identically on the punctured dense set and hence everywhere on the normal (in particular reduced) base change. We obtain a nontrivial compact elliptic action fixing the nonempty central fibre, contradicting Lemma 8. Thus p₀>0, and likewise p∞>0. The other eigenline has negative degree and no sections. Therefore H⁰(Ecal)=0 in every case.

The kernel of Lie(G)→Lie(C*) is zero and the map is surjective, so dim G=1. A connected one-dimensional complex Lie group is abelian: its Lie algebra is abelian and the group is generated by a neighbourhood on which the commuting flows give the local group. This proves case (b), including transitivity on C*.

**Check scope.** The review worker checked this entire argument against the posted proof. The separate root worker first reconstructed steps 1–4 in part, then performed a targeted check of steps 5–10 and the stronger fixed-point lemma. This record does not relabel that work as a full statement-only independent proof.

## 5. Corollaries 3–4 and Remark 9

For Corollary 3, LRS Theorem 5.2 explicitly states the HKP conclusion under a=0. In the a>0 case just proved, group orbits lie in two-dimensional fibres or have dimension at most one. None is open in a threefold.

For Corollary 4, HKP §1 identifies the underlying smooth point blow-up with P³ and proves that two such blow-ups are biholomorphic precisely when their centers belong to the same automorphism orbit. The exceptional P² must map to the exceptional P²: otherwise their intersection would give a curve contracted by a modification of P², which is impossible. The induced map therefore descends. This part of HKP does not use a=0. Aut(X) is a complex Lie group with at most countably many components. Each connected orbit has real dimension at most four and is covered by countably many immersed coordinate pieces, hence has measure zero. A full orbit is a countable union of such sets. If there were only countably many full orbits, the compact six-manifold would have measure zero, a contradiction. Thus there are uncountably many isomorphism classes among the point blow-ups.

For Remark 9, A≠1 with a one-dimensional complex fixed eigenspace has a two-dimensional rational fixed space. The invariant dimension on H¹ is also two. Formula (1) with s=2 gives r=3. Flow transport makes all smooth fibres isomorphic, and its return automorphism has precisely the asserted nonidentity linear part. The statement does not assert existence of this two-critical-value case.

## 6. Nearest published arguments and numerical assertions

CDP20 Theorem 2.1 was opened at `MT1`; its b₂-only hypothesis and nonholomorphic-map condition are exactly those used. The introduction and proof of its Corollary 2.3 separate that branch from Theorem 2.2. The failure discussed in Alpöge–Claude §10.4 is the passage from vanishing on the torsion-free cotangent quotient of a nonnormal fibre to vanishing of restricted ambient cotangent sections. The exact conormal sequence retains a torsion term. S6 II Theorem A makes that missing term explicit. The next version uses neither the false vanishing nor the invalid holomorphic-fibration sign assertion.

HKP §1 was read through the orbit/blow-up argument and the proof of Corollary 1.3. The latter expresses an additional vector field as meromorphic coefficients times generically independent fields, then invokes constancy of meromorphic functions. That last implication has a=0 as its hypothesis. The comb examples in S6 II Proposition 23.4 have h⁰(T)=2m+1 for m≥12, and Proposition 31.5 names this counterexample to the unconditional bound. The numerical check verifies the section count from all nonnegative rank-two splittings of the stated degree, with the m=12 value 25. It does not independently reconstruct the entire geometric comb family or its direct-image bundle.

The numerical checks also reproduce the Riemann–Roch polynomial from characteristic series and the cyclotomic possibilities from polynomial division. The artificial CP³ control has χ(T)=15 and e/2=2, rejecting the formula with its b₂ hypothesis deleted. The determinant-one matrix [[2,1],[1,1]] has trace 3, rejecting an unsupported inference from lattice preservation alone to finite order. Positivity of both endpoint weights is analytically proved above; enumerating 175 compatible weight pairs checks the arithmetic consequence, not the analytic positivity theorem.
