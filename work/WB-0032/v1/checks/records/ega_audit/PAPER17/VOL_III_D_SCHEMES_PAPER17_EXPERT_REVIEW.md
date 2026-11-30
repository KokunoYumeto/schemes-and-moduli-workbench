# Paper XVII: complete expert reading

Reader: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort unavailable. This is a source-aware proof and credit review, not a blind reconstruction. No blind-worker record is opened.

Start recorded: 2026-11-30 03:55:17 UTC. Initial TeX SHA256: `13f01e8b61214775e8557550c1dc3ec463217ba40e2c6a1a87152968d3dfa1b1`. Initial bibliography SHA256: `e7cc582b5fd11d0db8d3104ca3ed0165121ec13b46793bafab149e01f94c891e`. Immutable working copies are in `work/paper17_ega_review/`.

## Reading progress

Lines 1–260 read completely. Review continues; no full-pass outcome is asserted yet.

## Findings

None transmitted in this initial range. The central-projection theorem continues in the next range, and its proof is not yet reviewed.


## Completed whole expert pass

Completed by 2026-11-30 03:57:34 UTC. Every line of the initial TeX was read in consecutive ranges 1–260, 261–520, 521–800, 801–1080, 1081–1340 and 1341–1536. The complete bibliography, lines 1–157, was then read. This covers title, disclosure, every main theorem and numbered ancillary statement, every proof, source-credit discussion, final reduction lemmas, availability text and all bibliographic entries.

**Outcome: no mathematical defect found at the stated hypotheses.** The following points were checked as proof obligations, not inferred merely from the source audit:

* The jet count uses the strict integral threshold. Finite independence and the actual closed union of representers justify both projection limits, without identifying the theta image by definition.
* Weighted translations and convolution use the first-variable conjugate convention consistently. Invariance of the kernel gives the quotient compression, not a restriction to the orthogonal complement.
* The Green integration-by-parts argument works in the weak first-order domains and does not differentiate the jump of the logarithmic weight derivative. Its positive-sector form and the summable real diagonal imply trace class before compact spectral theory is invoked.
* The compact flag lemma explicitly requires one-dimensional increments and a complete flag. Its norm-small lower block and Riesz projection argument establish algebraic multiplicities. The finite-dimensional and zero-space boundary cases cause no additional conclusion.
* The central adjoint generalized eigenspace is exactly the span of central jets. Projected noncentral jets remain finitely independent and total, so rational functional calculus determines the operator without an assumed primal basis. The functional equation, exponential cancellation and complete parity blocks give the stated determinant powers.
* The fixed Hecke convention has gamma shifts compatible with the local unitary character and norm-square normalization at complex places. The pure norm poles are shifted and the pole-clearing factors transform correctly under the contragredient functional equation. No factor is counted twice.
* The three nonsimilarity cases are exhaustive. The all-axis case retains the finite real zeros; real-axis growth forces imaginary counting to exceed every linear bound, hence close same-sign pairs. Orthogonal deletion of the finite central adjoint space preserves their coalescence. The bounded-similarity contradiction and internal cosine version are valid.
* The heat proof derives trace-norm continuity from the fixed Green factor. The compact flag determines the positive-time spectral radius under RH. At small time, commutation permits strong convergence to multiply a fixed trace-class operator on the correct side; absolute trace-norm integrability near zero is not claimed.
* Both final analytic reduction lemmas were checked in full. The tangent map is the correct strip-to-disk map; the reciprocal-growth exponent and cutoff exponent are compatible because of the wider-strip margin. Bounded zero-free factors need not be outer. Contour shifting, weighted convolution and the two exponential-line estimates give the stated norm convergence. The multiplier proof's interval block estimate is summable after the polynomial weight ratio. Neither lemma closes the separate arithmetic synthesis gate.

The actual earlier Goyal/Naslund/Refine projection passages are credited. Later formalization statements and externally reported compilation remain distinct from local proof verification. The Connes/Meyer comparison relies on root's separately recorded primary reading, not an unperformed fresh reading by this reviewer.

## First targeted version comparison

At 2026-11-30 03:57:34 UTC, the current TeX was `680566cf3cfa6553cc4be9299962666c2bfe9d155fd5d2b409aecc0c2cf1bc26` (1555 lines), bibliography `75c6356d282068b4a6e85f80fdcd84de0ba7ef9876b773b826aae28599e8329c`. The complete diff from the whole-read version was opened: the known-results/contribution table, descriptive names replacing overflowing external identifiers, and the Naslund provenance wording. These changes preserve the mathematical scope and source distinctions. No second whole expert reading is claimed for this targeted comparison.

## Presentation finding transmitted

Protect proper names in the Connes/Meyer article titles and the RiemannMasullo title from plainnat case folding. This is a bibliographic presentation issue, not a mathematical correction. A separate newcomer pass will inspect the full built PDF and all later edits will receive exact bounded confirmation.


## Final candidate: targeted expert comparison

At 2026-11-30 04:03:35 UTC the complete diff from the whole newcomer source was opened. Current TeX SHA256 is `bb29ab217ab31717d35e842af4b4cf691670ad267a38437a966cdee1a4dfdc3e` (1563 lines); bibliography SHA256 is `a8935563e96449d575f9c7954f03b6794030a55cbd86997bf1f19cec4ec461de` (173 lines).

The diff applies all requested first-use clarifications, changes the Green diagonal sum to nonnegative for the allowed empty zero set, defines the eta series, protects the proper names, and keeps Theorem C in one minipage. It also explicitly retains the Riemann alpha=1/2 specialization in Theorem D and specifies operator norm in Theorem E. These are compatible with the previously read proofs. The finite divisor D and B_D replace the ambiguous B_S consistently throughout the one-generator proof.

All sixteen bibliography entries gain a verification-status field while retaining the exact bounded verification descriptions. Simon's trace-ideal locator is added to that description. Those fields describe the source verification scope; they do not erase the explicit no-local-Lean/no-full-import qualifications.

Outcome: **PASS, no proof repair required.** This is a bounded version comparison following the complete initial expert reading, not a new whole-manuscript reading. The final PDF target remains to be bound to this source version.


## Final parity refinement and final coverage


Final targets: TeX 7cff70ad3bcbc7e97a9a2c14dcaa82992f826bfe7fec47850e5712cc92c45059; bibliography a8935563e96449d575f9c7954f03b6794030a55cbd86997bf1f19cec4ec461de; PDF 094ae856cb9bb3a5df1194711df1d32262cc34eda681bba2993462920a338124 (21 pages). Final bounded reading completed by 2026-11-30 04:09:20 UTC; receipt sealed 2026-11-30 04:11:24 UTC.
The complete new parity paragraph was read in the source and in rendered page12. It defines q_{z,j}=Qp_{z,j} at first use. Reflection sends q_{z,j} to (−1)^j q_{−z,j}. For an even multiplier F, its derivative of order j−l at −z is (−1)^(j−l) times its derivative at z. Therefore q_{z,j} ± (−1)^j q_{−z,j} maps to the span of the same-parity combinations of orders l≤j. Finite independence gives one-dimensional increments and projection of the dense full jet span gives density. The compact flag lemma applies with its exact hypotheses. The initially missing q definition was requested and is present in this final version.

The other changes after the preceding candidate are minipages around the complete statements of D, E and Lemma10.1. They are layout-only. All earlier first-use, empty-zero-set and bibliography corrections remain present. The initial complete expert pass and the exact subsequent differences together cover every final mathematical statement and proof. Final source/proof outcome: PASS. This is not a new whole reading of the final version. Root owns the final page-image inspection and publication gate.
