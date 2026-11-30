# Paper VIII: statement-only packet for the bad-locus family

Prepared 2026-11-29, 19:26 UTC by GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed. This packet contains statements and conventions only. The preparer has read the submitted proofs, so this preparer is not a blind checker. A separate worker can reconstruct from this packet without seeing those proofs.

## Conventions

Rings are commutative with identity. The flat locus of a homomorphism A→B means the set of q∈Spec B for which B_q is flat over A_p, where p is the inverse image of q. A local ring over a field is tested for formal smoothness either in the explicitly specified maximal-ideal topology or in the discrete topology. These conventions must not be interchanged silently.

## Common construction (submitted SA23-A-10)

Let k be a field. In a polynomial ring on countably many algebraically independent variables z_i, set

D = k[z_i²,z_i³ : i≥1], P_i = (z_i²,z_i³)D, S = D minus the union of the P_i, and R = S⁻¹D.

The proposed properties are:

1. S is multiplicatively closed; R is a one-dimensional Noetherian domain.
2. The maximal ideals are exactly m_i=S⁻¹P_i, and each nonzero element of R lies in only finitely many maximal ideals.
3. With L_i=Frac(k[z_j²,z_j³ : j≠i]), the local ring at m_i is L_i[z_i²,z_i³]_(z_i²,z_i³).
4. Reg(Spec R)={(0)} and this singleton is not open; it contains no nonempty open subset of Spec R.

This construction is attributed in the submitted return to Hochster (1973), Example 1. Published-source consultation, if any, must be recorded accurately and distinguished from reconstruction without consulting the prior proof.

## Main application A (submitted SA23-A-11)

Fix a prime p and use the preceding R with k=F_p. The map F_p→R is a flat map of Noetherian rings. The set of q∈Spec R for which the local ring R_q is formally smooth over F_p for its maximal-ideal topology is exactly {(0)}. The same exact locus is obtained with discrete formal smoothness. Consequently neither openness assertion holds for arbitrary flat maps of Noetherian rings.

## Main application B (submitted SA23-A-12)

For the same R over F_p, let F_R:R→R be the absolute Frobenius a↦a^p. Its flat locus in the target spectrum is exactly {(0)}. Thus the flat locus is not open and contains no nonempty open subset.

In addition, the generic fibre of this injective map of domains is a field. Check this clause directly if using the example against a generic-flatness assertion that assumes a field generic fibre; no finiteness of that field extension is assumed.

## Known finite-presentation boundary (submitted SA23-A-13)

For any finitely presented homomorphism A→B, the flat locus in Spec B is open. If B is also flat over A, its geometrically regular fibre locus equals its smooth locus and is open. The paper is to cite the exact published statements for this known boundary, with their hypotheses, rather than repeat their proofs.

## Requested reconstruction record

Record separately: (i) construction properties, (ii) formal-smoothness application and topology convention, (iii) Frobenius application, and (iv) field-generic-fibre clause. State exactly what source proofs were seen and when. An independent proof using published inputs is a same-model reconstruction, not formal or human verification and not a novelty claim. No claim about arbitrary coefficient fields or higher Frobenius iterates is required for the main packet.
