# Paper XVII: additive review of the MAS-11 completion and radial-sector clauses

## Status and exact limits

PASS for the bounded additions described below. This is an additive source-aware expert review followed by a distinct bounded newcomer reading. It is not another whole-manuscript reading, an independent blind reconstruction, an independent Lean run, or a page-image inspection. The earlier whole expert/newcomer passes remain recorded at their actual versions in the unchanged review seal; this addendum extends their coverage to v7. Root retains the publication and final visual-layout gates.

Reviewer: /root/ega_audit. Model: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting unavailable. Recording began at 2026-11-30 04:27:15 UTC. Final integrity seal: 2026-11-30 04:29:17 UTC.

Final targets:

- TeX: dabdf8bf8863238e01b6fc0c097a30c7acc352a50eb5fa7aa828b7e037506e86.
- Bibliography: 5fd0c7db1ba43550d97420e0508efb4a28b211e25d74481c7fb60e22dcf00bd9.
- PDF: 6856de4303a6ff609417bc7a3b261621d9334e2e662a9cb1952f1e1188f06b39; 23 pages.
- Extracted PDF text used for this bounded reading: 47a4d2ae82a31606c72c903741387b9f906b372d2cb53fffb1a27a5d1c75dfa9.

The frozen v6 TeX, bibliography and PDF were compared with v7 in full unified diffs. The mathematical delta consists of the finite Euler factors, the three added Section 6 paragraphs, and the centered multiplicative-test substitution in Proposition 9.2. The sole bibliography delta is DLMFDirichlet. No additional change to the five main statements or their proofs was found in that comparison.

## Actual reading sequence and exposure

1. Before the final pass, the new Section 6 text was read in two intermediate versions: TeX d733ecc3cecb8e2cdb1b04d63363e89cd3423a22eaeae16a3ca214e369adc937 (observed at 04:21:05 UTC), then 45c463e23a0a10a6a17e297f6d4483abb552b7ef7226366d10b8523f94753259 after replacement of point evaluation by the L2 compact-character coefficient. These were bounded reads, not whole passes. The three findings below were sent to root and corrected.
2. Final expert comparison: the complete frozen-v6/v7 TeX and bibliography diffs; contextual TeX lines 878–1118 and 1360–1450; all added proof calculations; new bibliography entry at lines 91–99. Final additions lie at lines 908–911, 963–1074 and 1413–1421.
3. Source comparison: the complete 156-line supplied MAS-11 body was reread from provided_trace_record_50.tex. Original Masullo p.445 was reread completely; original PDF pages 541–543 were freshly extracted and read, including the exact section and compactness statements on p.542. The whole returned DLMF §25.15 HTML had been opened/read in the initial addendum source check, including equations 25.15.5–6 and their primitive-character hypotheses.
4. After the expert checks, a separate newcomer pass read the final PDF text on pages 12–15, 18 and 22 in full, without truncation. These pages contain the entire Section 6 additions and their surrounding conventions, all of the new multiplicative substitution, and the DLMF bibliography entry. Bars and some mathematical glyphs lost in text extraction were checked against the TeX; this is not a claim to have viewed the PDF page images.

No blind-worker file was opened. The existing source-audit seal was not reopened for modification. Previously audited Hecke theory is reused at its recorded scope; no new claim of having read its entire proof is made.

## Expert findings and resolutions

### 1. Finite Euler factors and primitive Dirichlet normalization — PASS

At an unramified finite place the stated factor is the usual reciprocal of \(1-\chi_v(\varpi_v)q_v^{-s}\); the ramified local factor is one. The uniformizer and residue cardinality are defined on first use.

For a primitive Dirichlet character of conductor \(q>1\), the displayed completed function and root number agree with the standard completed form of DLMF 25.15.5–6. In the manuscript's Hecke convention over the rational field,
\[
q^{s/2}\pi^{-(s+\kappa)/2}\Gamma((s+\kappa)/2)L(s,\chi)
\]
differs from the Dirichlet completion by exactly \(q^{\kappa/2}\). It is a nonzero constant, so it cancels after central-zero removal and division by the value at zero. A primitive principal character has conductor one; thus the separate conductor-one zeta pole factor and root number are correct. The DLMF sum over residue classes agrees with its published sum ending at \(q-1\), since the missing endpoint has character value zero when \(q>1\).

This is an exact convention specialization of known formulas, not a new functional-equation proof.

### 2. Conjugation and the boundary-width specialization — PASS

Unitarity gives the inverse-character identity by conjugating each local factor. The conductor remains unchanged, \(t_v\) and \(m_v\) change sign, and real parity is unchanged. The pure norm pole factors also conjugate correctly. Consequently central orders agree, central-zero-removed functions conjugate, and the normalizing constants satisfy \(a_{\chi^{-1}}=\overline{a_\chi}\). On the real axis the paired ratio is \(|f_\chi(x)|^2/|a_\chi|^2\), strictly positive away from its real zeros.

Conjugating the functional equation gives the reverse equation with coefficient \(\overline{\epsilon_\chi}\). Composing the two yields
\((1-|\epsilon_\chi|^2)F_\chi=0\). The completed function is not identically zero, proving the added modulus-one conclusion.

Nonvanishing on the line \(\Re s=1\) is expressly an additional input for both members of the fixed pair. The functional equation then excludes zeros on \(\Re s=0\) as well. All completed zeros are interior for half-width \(1/2\), so the earlier interior-jet proofs apply. The added paragraph preserves the broader half-width \(>1/2\) formulation without importing that extra input. It does not assert a character-uniform bound.

### 3. Centered radial gauge, compact projection and quotient restriction — PASS after precision fixes

The final text explicitly specializes Masullo's independent centering parameter to \(a=1/2\). Original p.445 permits general \(a\); choosing a unitary base point does not itself force that centering. This distinction corrects the initial attribution.

The displayed integral is now correctly called the squared ambient norm. With compact Haar mass one, multiplication by \(\overline{\chi(g)}\) and the norm coordinate give an isometry. The final inverse is the compact-character coefficient
\[
h(u)=\chi(a_u)\int_{C_K^1}\chi(k)\Phi(ka_u)\,dk.
\]
It is well-defined on L2 classes by Fubini and averaging. The former point-evaluation inverse is absent.

Because the radial section is multiplicative, direct substitution in the declared regular action gives
\(\mathcal U_\chi^{-1}\mathcal R_v\mathcal U_\chi=\chi(a_v)T_v\).
Thus the inverse scalar in the following sentence has the correct orientation. Inversion gives \(h(u)\mapsto h(-u)\) in the inverse-character gauge; the even weight makes it unitary.

The compact-character integral has norm at most one, is idempotent, and has the required conjugate covariance. The final text now supplies the necessary quotient step: compact translations preserve the centered theta image. Translating a polar-free Schwartz seed preserves both its value at zero and its zero integral, and the norm-one hypothesis preserves the centering factor. Closedness therefore permits compact averaging, so the projection descends to the quotient. Restriction of a dense dual span to the projected sector remains dense: a functional on that sector extends by composition with the bounded projection.

This identifies coordinates and transfers a density assertion if available. It does not prove the spectral synthesis equality \(V_\chi=J_\chi\); the manuscript explicitly retains that hypothesis.

### 4. Multiplicative compact-test obstruction — PASS

The new substitution
\[
h(u)=e^{u/2}\varphi(e^u)
\]
gives the printed Mellin identity under \(t=e^u\). Its inverse is
\(\varphi(t)=t^{-1/2}h(\log t)\). Both maps preserve smoothness and compact support on their respective open domains. The previously proved rapid vertical decay obstruction therefore applies to the centered multiplicative test class with exactly the same sampling points and reciprocal-square values. No assertion about noncompact tests is introduced.

## Distinct newcomer findings

The final PDF text defines the extra local symbols, makes the conductor-one exception explicit, distinguishes the original Hecke completion from its customary Dirichlet constant multiple, and states the boundary nonvanishing assumption before using width \(1/2\). The squared norm and L2-safe inverse clarify the radial identification. The regular action is defined before its scalar is computed. Compact projection is shown to descend before the dual-density restriction is asserted. The last sentence preserves the independent synthesis gate.

The multiplicative-test paragraph appears within the exact obstruction proof and explains both the coordinate change and the unchanged test class. The new NIST citation resolves in the text and bibliography, with the precise equation locators. No further repair is requested in this bounded final reading.

## Primary source receipts and attribution limits

- Masullo, A. M. (2026, November 20). The music of the primes. Draft, pp.445 and 541–543; particularly Notation 10.2.2.1, equations 10.2.2.1–2, Lemma A.1.3.4(3), and Theorem A.1.4.3(1).
  Source URL: https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf
  Cached PDF SHA256: e039d3f6cf0a4b14f03c7edb85097752dd65c0a2fe543c76fe992be234f97bf5.
  Page 445 text SHA256: 2109231d04ae64749d2ccbce674786a1b787f2aaad0caa36477a5e38069852f1.
  The compactness and section results are recalled on p.542; this addendum did not read a separate full proof of those classical results.
- National Institute of Standards and Technology. (n.d.). NIST Digital Library of Mathematical Functions, §25.15, particularly equations 25.15.5–6. https://dlmf.nist.gov/25.15
  The primary HTML was opened and read. No local HTML/TeX hash or own failed download receipt is claimed. Root's separately logged TeX retrieval failures are not this reviewer's retrieval events. The final bibliography correctly distinguishes that limitation.
- Supplied MAS-11 body: research_cache/paper17_ega/provided_trace_record_50.tex, all 156 lines; SHA256 199c834256225d7c35cd7813fc0a90dc091a76277d4280d9a2ca1b2a217198d4. This is the supplied source claim, not an additional primary publication.

## Preserved records

The pre-addendum review seal remains byte-for-byte unchanged at SHA256 75c30736ea85a26b64272fb6be94ffd836d50c106783b7c81940c117e180e949. The source-audit seal remains unchanged at d2a0149c5971aa4bd4bbbab9d14fe91d5dfd73a2202f7feba555609005f7cc6e. Their contained artifact hashes are also checked before this new seal is written.

No manuscript, bibliography, central inventory, crosswalk or earlier review file was edited. No new publication gate is asserted.
