# Whole-proof reading of the final image reconstruction

**Checker:** GPT-6 Astra Pro, agent `/root/block`; numerical effort not surfaced. This is a targeted reading after a separately frozen same-model statement-first reconstruction. No human, different-model, or formal verification is claimed.

**Frozen report:** `research/blind_image/report.md`, 347 lines, SHA256 `bb9499cc6064c869fac7b6f3e507d33457de27446aa9faa6721a55c2c171c753`, frozen 2026-11-27 09:59:19 UTC. **Later reviewer comparison:** `research/blind_image/comparison.md`, 131 lines, SHA256 `a45b50b2e975940bd3bfc795031cca59be7348a34e70dcf6784a6a6531f8524e`.

The complete report, comparison, 47-line statement packet, 55-line exposure log, 33-line attempts record, and freeze manifest were read. Every frozen-file hash, including the permitted Hasse-only dependencies, was checked. All frozen bytes remain unchanged.

## Verdict and independence boundary

No defect was found in the complete geometric or arithmetic synthesis, or in the reviewer's later comparison with the author's route. The independent reconstruction uses the seven explicitly supplied established statements, together with the expressly permitted prior Hasse-only construction. It does not independently re-prove the natural subgroup theorem, broader invariant-covector theorem, or full-stabilizer criterion. The provenance record discloses prior related cubic and group exposure.

The new reconstruction covers nonemptiness, equality of smooth and coherent-ordinary images, generic stable corank one, common-axis inertia, its nontriviality and normal generation, absence of invariant vectors, absolute irreducibility of W, the full geometric image, and the actual arithmetic inverse image. It concerns the canonical relative quotient, not the unquotiented arithmetic cohomology.

## Stable corank and the local lattice

The permitted ordinary nodal cubic meets a smooth ordinary cubic in one length-two point and otherwise reduced points. Its finite intersection algebra has one Frobenius-zero line and bijective constant directions. The exact union sequence proves stable corank one because a kernel vector and any possible preimage of it must lie in that intersection term. Adding transverse ordinary cubics preserves the conclusion; removal of the bijective ambient contribution also preserves it. The first and second iterate rank conditions define a nonempty open in the integral Hasse divisor, proving geometric generic stability.

The strict-henselian residue field need not be perfect. The special fixed-point scheme is nevertheless finite étale and has 2^(r−1) points spanning the geometric stable hyperplane. Separably closedness places those points in the residue field. The total fixed-point equations have identity Jacobian and are étale, so henselian lifting gives r−1 integral fixed vectors. No finiteness of the total fixed-point scheme over the trait is assumed.

Completing these vectors to a lattice basis gives Phi(e0) = a e0 + sum b_i e_i, with valuation(a) = 1. The fixed equations give either z = 0 and binary stable coordinates, or z = 1/a with Artin–Schreier stable coordinates. Thus inertia is a common-axis shear group. When nontrivial, its fixed space is precisely the integral hyperplane. This also explains why the bare primal fixed-vector equation cannot exclude a pole.

## Global geometry and irreducibility

Purity applies to the quotient by the normal closure of generic inertia: normalization is finite, the source is normal, projective space is regular, and the quotient is unramified in codimension one. Projective simple connectedness therefore makes the quotient trivial. The unique geometric Hasse component gives a single conjugacy orbit inside G itself. The natural GL8 subgroup makes G nontrivial, and hence forces nontrivial inertia.

A global invariant vector extends over the generic Hasse divisor because its inertia-fixed coordinates belong to the integral hyperplane. It is already regular at every other divisorial point, extends across projective space by normality, and vanishes because H0(Omega^1) = 0. This proves V^G = 0 separately from the parity-dependent covector calculation.

Over any coefficient extension, a nonzero invariant subspace of W contains a vector moved by some shear group. Applying every member of that group places its whole direction space in the subspace. Conjugacy supplies all direction spaces, whose span is W. This proves absolute irreducibility without an arithmetic orbit hypothesis. The hypotheses of the supplied full-stabilizer criterion are then all satisfied.

## Arithmetic action

The fundamental-group exact sequence is available because the smooth ordinary locus is geometrically connected; it does not require a ground-field rational point. The inherited Galois module of covectors is the permutation representation on the three nonzero dual Verschiebung points. Its dual is the same permutation representation in the delta-function basis. Arithmetic monodromy therefore surjects onto the actual group H, and geometric monodromy supplies the full kernel. Containing that kernel and mapping onto H proves equality with the entire inverse image, including all translation matrices. No splitting of the field's fundamental-group sequence and no equality H = S3 are used.

## Comparison with the author route

The author obtains generic stable corank one from normalized Cartier tensor identities and squarefreeness. The complete comparison correctly distinguishes symmetry of the bilinear product from symmetry of its matrix, which is not assumed in higher degree. It checks the derivation recurrence and the left/right kernel pairing needed for the semilinear transpose convention.

The author's rank-one contraction contradiction gives nontrivial inertia directly from Hasse integrality. The independent reconstruction instead uses the natural subgroup and purity. Both routes establish nontriviality before using the integral fixed hyperplane or the nonempty one-orbit theorem. The later group and arithmetic arguments agree.

The reviewer also checked the reproduced ordinary covector calculation while retaining its inherited-input scope. The sole identified typographical issue, an unclosed quotation in the companion theorem title, has been repaired in the current manuscript. No mathematical proof change was required.

## Normal generation after full image

The additional corollary in all_degree_image.tex is an author-visible consequence, not part of the frozen image report. If H acts naturally on U and fixes C, then U is contained in W and a splitting V = W direct_sum Q0 can be chosen with Q0 contained in C. In that splitting H lies in the Levi subgroup. Its normal closure contains all Levi transvections by conjugacy, hence the full GL(W). The commutator [g, tau_(v tensor phi)] equals tau_((g−1)v tensor phi); choosing a transvection g with (g−1)v = w gives every rank-one translation. These span Hom(Q0,W). Thus every natural GL8 block normally generates the full geometric group. This settles the existing normal-generation question after, and as a consequence of, the full-image theorem; it is not used circularly in that theorem.
