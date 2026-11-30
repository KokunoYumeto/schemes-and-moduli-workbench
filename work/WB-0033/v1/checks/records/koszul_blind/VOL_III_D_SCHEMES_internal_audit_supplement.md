# Internal audit supplement to the preserved reconstruction

**Date:** 2026-11-29.  
**Exposure:** unchanged; no mathematical literature, target proof, or other worker's audit consulted.  
**Purpose:** clarify two ideal-level and filtration-order boundary points without modifying the original attempt.

## 1. The failure of Koszul regularity for I in Main C is intrinsic to the ideal

The original reconstruction computes `H_1(K_R(y))=0⊕V≠0`. If “I is Koszul-regular” means that some finite family generating `I` is Koszul-regular, the conclusion is still valid.

Indeed, Main B's auxiliary Koszul-to-associated-graded lemma applies to every ring with `M=R`. A Koszul-regular generating family of length `a` would therefore make `I/I²` free of rank `a` over `S=R/I`. In the example,

`I/I² = yD/y²D ≅ D/yD = B`,

as an `S=B⋉V`-module, where `B=k[x]_(x)` and the nonzero square-zero ideal `0⊕V` annihilates this module. Its residue-field dimension is one: after tensoring with `S/(x,V)=k`, the result is `k`. Hence a free presentation would have to have rank `a=1`. But the rank-one free module `S` is not annihilated by `0⊕V`: any nonzero element of that ideal acts nontrivially on `1∈S`. Thus `I/I²` is not free, and no finite Koszul-regular generating family can exist.

Equivalently, any singleton generator of the same nonzero principal ideal is a unit multiple of `y` in this local ring. To verify that assertion directly, if `g=by` and `y=ag`, then `(1−ab)y=0`. If `ab` were in the maximal ideal, `1−ab` would be a unit and would force `y=0`, which is false. Thus `ab`, and consequently both `a` and `b`, are units. Such a generator has the same nonzero annihilator as `y`.

This argument removes any possible distinction between failure for the displayed family and failure for the ideal itself.

## 2. Redundant families in the finite nonzero local clause of Main B

The original proof did not assume that the family was minimal. Its final observation that redundancy is impossible under the finite nonzero local conclusion can be checked directly from quasi-regularity.

Let `M/IM≠0`. If, for example, `f_i=∑_(j≠i)a_j f_j`, choose a nonzero class `m̄∈M/IM`. The homogeneous polynomial

`m̄ T_i−∑_(j≠i)(a_j m̄)T_j`

is nonzero, since its coefficient at `T_i` is `m̄`, but it maps to zero in `IM/I²M`. This contradicts the degree-one injectivity of the quasi-regularity map. In the finite nonzero local proper-ideal setting, Nakayama supplies `M/IM≠0`. Therefore no redundant generating family can satisfy the Ext hypothesis in that clause. No assertion of this kind is needed when the quotient is zero.

## 3. Reordering Main D does not bypass its separated-quotient condition

In Main D, write `u=1−t`. On `gr_F M`, the reordered sequence `(u,s)` is in fact ordinary regular. Multiplication by `u` is injective on the degree-zero summand `A` and is the identity on every `k·ε_n` summand. Its quotient is `A/uA≅k[s]` in filtration degree zero; multiplication by `s` is injective there, and the final quotient is `k`.

On the actual module, however,

`M/uM ≅ k⊕k[s]`.

The image of `F^nM=t^n k[t]⊕0` in this quotient is `k⊕0` for every `n≥1`, because `t=1` in the first quotient `k[t]/(1−t)`. The induced quotient filtration is therefore not separated. This explains why this reordered ordinary graded sequence is compatible with the failure already computed; it does not meet the separated-quotient condition that the original ordering meets.

## 4. Audit of the multiplicative resolution and convergence arguments

The following possible gaps were checked and ruled out internally:

- At each stage of the multiplicative resolution in Main A, finitely many variables suffice because the components are finite over a Noetherian ring. In a fixed degree only finitely many later variables can contribute. The resulting resolution need not terminate; termination is neither assumed nor required.
- In an even divided-power extension, the new differential squares to zero because the prescribed differential is an odd element with square zero. In an odd exterior extension, the derivative of the relation `z²=0` is zero because the prescribed differential is even and commutes with `z`.
- The canonical degree-one Tor isomorphism is the connecting map for `0→I→R→R/I→0`; the degree-one generator corresponding to `f_i` is represented by `e_i`. Multiplication is represented by the differential graded algebra, so the map used in the cone argument is the actual canonical exterior map.
- Exactness of the cone after reducing modulo `I` may safely be further reduced to the residue field: it is a bounded-below exact complex of projective modules and therefore splits. The subsequent finite-free Nakayama argument uses finiteness only one degree at a time, so an infinite resolution presents no problem.
- In Main B the double complex is first quadrant and its Koszul index is bounded, so the two spectral sequences have ordinary convergent totalizations. The earliest possible Koszul cohomology term cannot support or receive a nonzero higher differential.
- In the complete lifting proof, the corrections determine compatible residues modulo every filtration level; the given inverse-limit isomorphism supplies the required element. Continuity follows from the submodule condition before passing to any limit, and separation is used only after the residual lies in all filtration levels.

No mathematical correction to the preserved original proof was needed. This supplement strengthens the explicit treatment of the scope of C and the ordering boundary in D.
