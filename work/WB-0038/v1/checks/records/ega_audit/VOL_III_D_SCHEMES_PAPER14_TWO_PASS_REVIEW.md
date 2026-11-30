# Paper XIV — separate expert and newcomer readings

Auditor: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed. This is a source-aware same-model review, not a blind reconstruction, human review, or formal verification. No blind-worker output has been opened.

## Expert pass, 29 November 23:58–23:59 UTC

The entire initial854-line TeX source was read, title through closing methodology and bibliography invocation, in four contiguous untruncated chunks. Source SHA256:7c3c34b1116a93065721825717b361eab274df6cd48f36553e2974b757969d2e. Every numbered statement and proof, all historical claims, the contemporary comparison and disclosure were included. The initial bibliographic database was still being assembled; its complete separate reading followed at the hash below.

The main known Hilbert theorem and analytic genus-zero criterion have exact Simon credit. The nonseparable reduction is valid. The coefficient-domination lemma works with complex coefficients after absolute majorization, and division by the actual leading monomial correctly handles zeros at the origin. The three-sector proof has the correct conjugate rotation, sector width, exponential decay and product identity. Simon's coefficient-proof correction preserves the valid theorem.

The semifinite proof was checked throughout: the domain1+J is multiplicatively closed; positive logarithmic parts are integrable; normalized resolvent regularization avoids any scalar multiple of τ(1); the concavity argument covers operators without a bounded inverse; polar decomposition and the trace of A*A−1 give equal kernel traces; the one-invertible-factor passage is valid; the finite small-spectrum projection proves zero propagation; the second passage removes invertibility altogether. No finite trace, norm continuity or bounded-below condition was silently used.

The scalar corner-budget example gives max(1,a^t) for the at-most constraint in the diffuse algebra, including the zero corner, and also refutes the strict inequality version. The compact diagonal example correctly distinguishes zero spectral-log determinant from rearrangement determinant1. The scalar-plus-compact obstruction and diffuse discontinuity example are valid. The polar-decomposition remark correctly retains conjugation.

The conditional1956 reconstruction uses the supplied mixed-rank vanishing rule to obtain minimal exponential type, proves the zero-free logarithm is constant by a disk derivative bound, and correctly passes from the closed span of primary spaces to a quasinilpotent quotient. The Riesz inverse argument accounts for non-completeness of generalized eigenvectors. Historical statements keep announcement, printed assertion, sufficient foundations and completed proof distinct. No current novelty or priority claim is made.

### Corrections sent after the expert pass

1. Replace the final B*HB in TheoremB's proof by B*H_0B, matching its defined variable.
2. State q∈Z_{≥0} in the coefficient-majorant lemma; z^q is a power-series monomial. The same explicit convention for m in the sector lemma is helpful.
3. In the zero-propagation paragraph, describe convergence for the finite normal functional X↦τ(PXP) applied to the spectral calculus of C. This avoids confusing P log(C+η)P with log of a compression. The existing argument is mathematically valid under the intended interpretation.
4. Simplify the radial-majorant example to the constant1, which is coefficientwise dominated by1+z although |1+z| vanishes at−1.

No theorem or proof blocker was found. These items are a notation correction and precision/exposition improvements, not changes of mathematical scope.

## Complete bibliography reading, recorded 2026-11-30T00:01:02.718527+00:00

The entire database VOL_III_D_SCHEMES_14_references.bib was read at SHA256e0014cb84067fe6e1b07d6820ecae1806ed165790fc4122d2abea5817071c97d. The source had meanwhile changed to2a8663c133f4c080b62f4534a59ff0cab13f816c0d9c680004fe9ebd12957f36 through the parent's metadata/catalogue edits. The bibliography accurately distinguishes this auditor's and the parent's original-reading scopes; no source exposure is inherited as a personal check. de la Harpe§3 and final HKS numbering are correct. Yin's source author is Sheng Yin and the source names model Astra without a numerical version or effort setting. OpenAI's36-line documentation does not itself specify a model. The printed final references and updated source will be included in the newcomer pass.

## Newcomer pass

Completed a distinct reader-focused pass through all14 pages of the built PDF, including every mathematical argument, historical comparison, method disclosure and all16 rendered references. The PDF text was read in four untruncated chunks: pages1–4,5–8,9–11,12–14. PDF SHA256:6ebbb3329a20c085f734b2a2b93508fd2514c17827f2f0408ea5849c284fbcd2. Corresponding inspected TeX:d405484584a64d72b71875faa3b420c5767a6bf0953369ff150e03c0401b6bcc; bibliography:c9a31b21d05c96af9f8f82e453ed32c8465a0d4a0e7328b580a5abf0851c9c73. This pass ended before the current record timestamp, 2026-11-30T00:02:55.677565+00:00. Extracted text is research_cache/paper14/P14_newcomer_initial.txt. No original PDF page-image inspection is claimed by this auditor; the parent owns layout/image review.

The repaired coefficient-majorant example and compressed spectral-functional explanation are clearer. Definitions and the four-step determinant extension have a coherent order. The finite-trace corollary is identified as known; the general proof does not imply trace-norm continuity. The counterexamples separate determinant definitions rather than conflating them. The conditional reconstruction is explicitly distinguished from both a historical completed proof and the known classical theorem. Later-printing and undated-sheet boundaries are repeated where needed without contradicting the introduction.

Reader-focused suggestions sent:

* Add year={n.d.} for ArchiveTrace; the current citation renders only the author and should display that it is undated.
* Protect Fredholm and Alexander Grothendieck in bibliography title fields, whose proper names were lowercased by the style.
* Define the general semifinite trace norm ∥K∥_1=τ(|K|) once before the regularization lemma.
* Make Example5.2's rank-one projection P explicit, rather than leaving its definition in the preceding example.
* The extracted page flow shows a short final reference page and split reference entries. This is a layout suggestion for the parent's actual image inspection, not an image-based verdict from this reviewer.

No further mathematical issue was found. Closing claims about the independent reconstruction remain subject to the parent's separate inspection of that record; this auditor has not opened it.


## Targeted expert confirmation of first corrections

At source SHA256d405484584a64d72b71875faa3b420c5767a6bf0953369ff150e03c0401b6bcc, all four expert corrections were actually reread: H_0 is consistent, q and m are explicitly nonnegative integers, the zero-propagation limit uses the finite normal functional with compression distinguished from logarithm of compression, and the constant-majorant example is direct. Simon's exact p.251 locator and the explicit catalogue citation were also confirmed. Final-source confirmation after remaining presentation changes is pending.


## Final added-unit expert review and separate newcomer review

Recorded 2026-11-30T00:11:11.547408+00:00. These are targeted reviews after the two complete passes above; they are not additional whole-manuscript readings. No blind-worker records were opened.

The complete newly added Remark `remark-spectral-floor-determinant` and its full proof were first read and attacked in expert mode at TeX SHA256f41c63ae6b88b5039772a351ea55a8b74edeb0a753e0cca50e74ef7fac6d3bda. The proof is valid:

* Normalized operator monotonicity passes to the extended logarithmic trace because τ(fδ(C)) and τ(fδ(D)) are finite. Together with upper semicontinuity this gives convergence along trace-norm approximants lying above the limit; the value−∞ is included.
* The fixed spectral projection E=1_[0,η0](H0) has trace at most ∥H0−1∥_1/(1−η0). The spectral floor Hη differs from H0 by a positive operator bounded byηE, proving trace-norm convergence without a finite-total-trace assumption.
* Hη−1 and B*HηB−1 belong to J. The congruence difference has trace norm at most∥B∥²ητ(E). The square root Hη^(1/2) also lies in1+J, since its difference from1 factors as(Hη−1)(Hη^(1/2)+1)^−1.
* For invertible B, both factors in the known product law are invertible and the second logarithmic term is finite. Taking limits proves the arbitrary/invertible case; independently established adjoint invariance reverses the order. This establishes the local input before its subsequent reuse and avoids circular use of full multiplicativity.
* For arbitrary B with ℓ(B*B)=−∞, the approximating congruence logarithms are−∞ and order forces the limiting logarithm to be−∞. When ℓ(B*B) is finite, addition of that fixed real number commutes with the extended limit. Both logarithmic sides remain in R∪{−∞}, so no∞−∞ operation occurs.

The initial sentence 'Their logarithmic traces are finite' was potentially ambiguous: unregularized ℓ(C),ℓ(D) can equal−∞. The parent replaced it by the exact statement that τ(fδ(C)) and τ(fδ(D)) are finite.

After that correction, the entire remark and full proof were read again separately in newcomer mode at final TeX SHA25682fc848e3ffab5a624a40a24c82a6e13ff053c9c0daccec3b1809abdf45f6bc8. Its order of explanation is coherent: order limit, finite-trace support, one invertible factor, arbitrary second factor, and the final half-log identity. Its independence from the earlier zero-propagation paragraph is accurate. No further mathematical or explanatory correction is required for the added unit.

### Final presentation confirmation

At the same final source hash, the added minimal-exponential-type/genus-product explanations, the compact diagonal rearrangement explanation, unified F_T notation, explicit general trace norm, explicit rank-one projection in Example5.2, and smaller bibliography environment were checked. The bibliography at SHA256935e17afd7d3601688abf3361fb1bc3c16f3c85b68e2a1d7d1c4053ed90bca17 contains the undated n.d. year and protected proper names. All requested precision fixes pass. The final PDF's page layout remains the parent's separate inspection; no new page-image claim is made here.

**Final targeted review outcome: PASS at source82fc848e3ffab5a624a40a24c82a6e13ff053c9c0daccec3b1809abdf45f6bc8 and bibliography935e17afd7d3601688abf3361fb1bc3c16f3c85b68e2a1d7d1c4053ed90bca17.**
