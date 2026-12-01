# Primary rational weak Lefschetz inputs: exact source scope

Auditor: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026.

This is a primary-source statement and locator report. It contains no inherited task proof or unpublished weak Lefschetz construction. The original 1973 note has **not** been opened. The usable replacement inputs below were opened in original sources. No full-proof certification of every cited classical work is asserted.

## 1. Berthelot 1973: original-note retrieval remains unsuccessful

Pierre Berthelot, *Sur le « théorème de Lefschetz faible » en cohomologie cristalline*, C. R. Acad. Sci. Paris Sér. A-B **277** (1973), A955–A958, séance of 12 November 1973; MR0349680; Zbl0268.14007.

The bibliography and date are confirmed in Illusie's original 1979 Astérisque article bibliography, as indexed by Numdam. The Academy's official archive page sends the 1966–1973 A/B series to Gallica catalogue identifier `cb34416987n`. The 1973 calendar, 12 November date route, issue-list API and SRU query returned HTTP403; the web opening was also unavailable. Those failures do not establish the theorem's exact hypotheses, and this report does not invent them.

The primary Katz–Messing 1974 article is available from Nicholas Katz's Princeton site. I visually read §I, p.73, and §II, p.74. Its exact weak-Lefschetz axiom is: for a smooth projective absolutely irreducible n-dimensional variety X over a finite field, there is d0(X) such that every smooth hypersurface section Y of degree d≥d0(X) induces an isomorphism in degree i≤n−2 and an injection in degree n−1. The following paragraph says that crystalline cohomology is one of the theories satisfying the axioms. This is an asymptotic statement over finite fields. It does **not** by itself establish the required every-smooth-ample-divisor statement over an arbitrary perfect field.

Katz–Messing asset: `VOL_III_B_CRYSTALS_research_sources/crystalline/berthelot1973/katz_messing1974.pdf`, 423170 bytes, SHA256 `9283138c8620fe8570f217c41d9a077f0b5fbc7d793ea97f4aed12396c2afa53`.
Acquisition: https://web.math.princeton.edu/~nmk/old/katzmessing.pdf .

## 2. Opened original Berthelot source for comparison and localization

Pierre Berthelot, *Géométrie rigide et cohomologie des variétés algébriques de caractéristique p*, Mémoires de la Société Mathématique de France, nouvelle série **23** (1986), 7–32; DOI10.24033/msmf.326.

Acquisition: https://numdam.org/item/MSMF_1986_2_23__R3_0.pdf .
Original asset: `VOL_III_B_CRYSTALS_research_sources/crystalline/berthelot1973/rigide86.pdf`, 1700787 bytes, SHA256 `dcbbfffefeb2b80a13de43c6d98ff3778792ea193839ba476c09517c4f827ad3`.

The scan includes a cover, so printed page m corresponds to PDF page m−5 in this asset.

| Input | Exact locator and statement | Scope checked |
|---|---|---|
| Crystalline comparison | Proposition2, printed p.14 (PDF9): if the valuation ring V is discretely valued and its residue field k is perfect, there is a canonical map from naive cohomology H*(X/K) to crystalline cohomology H*crys(X/W(k))⊗K, and it is an isomorphism when X is smooth over k. | Statement and preceding construction read; formula visually checked in the original scan. It is a statement about naive cohomology at this point. |
| Proper rigid/naive identification | §2.4, printed p.19 (PDF14): after defining rigid cohomology by compactification, the text explicitly identifies rigid with naive cohomology when X is proper. | Full local passage and the preceding independence statements read. Combining this with Proposition2 gives the proper smooth comparison, with the stated natural maps. |
| Smooth affine MW model | §2.1, printed pp.15–16 (PDF10–11), and §2.5(b), p.20 (PDF15): a smooth affine k-algebra has a smooth lift; its Monsky–Washnitzer cohomology is the de Rham cohomology of the weak completion after inverting p. The analytic strict-neighborhood description is identified with the rigid construction. | These passages and their construction context read. The resulting de Rham complex has no form degrees above the relative dimension of the smooth lift. This is the smooth-affine rigid/MW model; it is not ordinary affine crystalline cohomology. |
| Forget supports for proper schemes | §3.1(i), printed p.21 (PDF16): the canonical map Hc*(X/K)→Hrig*(X/K) is an isomorphism for X proper. | Statement visually checked; construction and independence through §3.3, pp.22–23 read. |
| Compact-support localization | §3.1(iii), printed p.21 (PDF16): for an open immersion U⊂X and Z=X\U, there is the long exact sequence …→Hc^(i−1)(Z)→Hc^i(U)→Hc^i(X)→Hc^i(Z)→Hc^(i+1)(U)→…. | Statement and all arrows visually checked. §3.2 gives the two-term support complex; §3.3, p.23 states that the listed properties follow from the definitions after independence of compactification. |

The article's general coefficient setup is a complete nonarchimedean characteristic-zero field K with residue characteristic p. For the application one takes V=W(k) and K=Frac W(k), where k is any perfect field. No finite-field restriction is imposed by these cited passages.

## 3. Opened original Kedlaya source for duality

Kiran S. Kedlaya, *Finiteness of rigid cohomology with coefficients*, arXiv:math/0208027v6 (3 November 2005), published in Duke Mathematical Journal **134** (2006), 15–97. The page locators below refer to the opened v6 author manuscript, not an inferred printed journal offset.

PDF acquisition: https://arxiv.org/pdf/math/0208027v6 .
PDF asset: `VOL_III_B_CRYSTALS_research_sources/crystalline/berthelot1973/kedlaya0208027v6.pdf`, 723053 bytes, SHA256 `a4668e61edff20999f5634b19fa372dbf29cbffe50d14180219d175c98583ba3`.

Original source acquisition: https://arxiv.org/src/math/0208027v6 .
Source asset: `VOL_III_B_CRYSTALS_research_sources/crystalline/berthelot1973/kedlaya0208027v6.src`, 64678 bytes, SHA256 `58d381444da2c21f119db2550316440b352d535d1c429ee4da4695e7cf771087`.
The source is a gzip-compressed single TeX file, not a tar archive. The first tar-extraction attempt failed; gzip decompression succeeded. The original bytes were not modified.

**Coefficient scope.** The §2 preamble, p.8, fixes a complete mixed-characteristic discrete valuation ring O with residue field k and fraction field K, and a Frobenius lift on K. It explicitly says that for perfect k and K=Frac W(k), the Witt Frobenius provides the required lift. Thus the source applies to every perfect k, with no finiteness restriction on k.

**Duality statement.** Theorem1.2.3, p.4: if E is an overconvergent F-isocrystal on a smooth k-scheme X of pure dimension d, then for every closed subscheme Z⊂X there is a natural perfect pairing

H^i_(Z,rig)(X/K,E) ⊗ H^(2d−i)_(c,rig)(Z/K,E∨) → K.

For Z=X and the constant coefficient isocrystal this is the ordinary rigid/compact-support duality pair. I read the theorem statement and §9.3, pp.63–65, including the proof of Theorem1.2.3. The paper proves duality by induction using finite étale pushforward and its affine-space duality calculation. This source check does not claim a new independent proof of all the lengthy preliminary analytic results.

**Further precise support.** Definition3.1.2 and the following paragraph, p.19, define continuous differential forms and their exterior powers; these are finite projective on a smooth dagger algebra. The smooth-affine MW lifting framework is §3.2, pp.20–21. Remark4.3.3, p.27, explicitly identifies rigid cohomology of a smooth affine scheme with the corresponding MW de Rham cohomology. The compact-support exact sequence is also displayed as (4.4.1.1), p.28, and recalled in §9.3, p.63. I read those exact passages.

## 4. What is and is not verified

The opened sources supply the proper smooth comparison, compact-support localization, smooth-affine de Rham model and Poincaré duality over any perfect field. In the smooth-affine model, the vanishing above the dimension follows directly from the length of that de Rham complex. These are sufficient classical inputs for the rational all-ample argument requested by the other worker.

The Berthelot1973 note itself remains unread; the Katz–Messing paragraph remains only a finite-field/asymptotic attribution. Some later Berthelot1996/1997 and Le Stum book routes returned403/503 or HTML access pages instead of PDFs. Their retrieval metadata are retained and they are not counted as read sources. No ordinary affine crystalline vanishing is invoked or asserted. No integral weak Lefschetz claim is certified by this source report.
