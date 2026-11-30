# Paper XVII: bounded primary-source and literature log

## Search and reading boundary

This log records source discovery, actual reading, and reported verification separately. GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort unavailable. No local Lean compilation or external kernel replay was attempted. External source copies are confined to `research_cache/paper17_ega/` and the previously existing `research_cache/trace_det/`.

The search was restricted to the current Masullo draft, author status, exact weighted spectral-synthesis and nuclearity repairs, and the standard Hecke/entire-function inputs needed for the remaining TRACE bodies. Root separately owns Meyer, Connes, and wider antecedent searches; they were not duplicated here. A failed or negative bounded search is not an absence or priority result.

## Original draft and machine-readable-source search

| Source | URL and version | Actual action | Result and limitation |
|---|---|---|---|
| Masullo original | <https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf>, 20 November 2026 | Reused original PDF, recomputed SHA256; opened additional exact text pages | 940-page identity agrees with the earlier audit. Only listed passages were read. |
| Author home | <https://sites.google.com/view/tmotp/home> | Entire returned primary page opened | Current status and original-draft linkage; not a proof verification. |
| Original-post page | <https://sites.google.com/view/tmotp/original-post> | Entire returned primary page opened | Original version remains distinguishable from planned revisions. |
| Author source search | Exact author/title combined with TeX/source terms; primary-site and recent-result search | Bounded web search | No author TeX located in the returned results. This does not establish that none exists. |
| Later transcription README | <https://github.com/mccorvie/riemann-masullo/blob/85e42e505b586f0fffe95572225664a8565b4724/transcription/README.md> | Complete 127-line README read | Repository-generated reading aid, explicitly subordinate to PDF; not author TeX. Reported glyph/model checks were not rerun. |
| Secondary atlas | `rlankenau.github.io/rh/masullo/` | Earlier discovery route only | Not used as a mathematical dependency or evidence of a complete proof reading. |

## Exact later repairs

### Weighted theta synthesis

Primary repository: <https://github.com/mccorvie/riemann-masullo>, pinned at `85e42e505b586f0fffe95572225664a8565b4724` (commit timestamp 2026-11-30T01:20:26Z). Repository metadata and the complete tree listing were obtained; only the selected source ranges in the source table were read.

The crucial opened definitions are `globalThetaSobolev` in `RiemannMasullo/Ch10_TraceSpectral/Sec1.lean` and `JetKernel`, `spectralStripMultiplicity`, and `SpectralStripJetIndex` in `Sec2.lean`. The public `spectralStripJet_commonKernel` uses the actual closure of the weighted polar-free theta embedding. `spectralStripJet_approximation`, `spectralStripJet_denseInterpolants`, and `spectralStripMarkushevichBasis` provide distinct approximation and basis interfaces. The generic analytic synthesis theorem and the final reverse-synthesis chain were read in bounded complete units; all analytic imported dependencies were not.

Primary historical repair: <https://github.com/mccorvie/riemann-masullo/pull/6465>. Contributor handle `sergmister`; created 2026-11-23T12:19:54Z, merged 2026-11-23T22:19:31Z; merge `da5df0d492609d1a79b410cc9545d373eb340fa6`. The entire PR body and exact metadata were read. It reports the three standard Lean axioms for the named target declarations, with the detailed Chapter 1 build qualification recorded in the audit. These are external reported checks, not checks executed by this audit.

Selected errata rows 152, 342, 756, and 757 were read completely. They distinguish the original projection counterexample, reverse theta-image synthesis, and independent primal-density issue. The whole large errata file was not read, and context-truncated search output was treated only as discovery.

### Cluster nuclearity

Primary current file: <https://github.com/mccorvie/riemann-masullo/blob/85e42e505b586f0fffe95572225664a8565b4724/RiemannMasullo/Ch10_TraceSpectral/Sec3_TraceClass.lean>. Header and exact terminal public statements/proofs were opened. The public result has no cluster-summability hypothesis: that data is produced internally. The imported cluster, Hecke-multiplier, good-height, and Mellin-decay proofs were not all read.

Primary historical repair: <https://github.com/mccorvie/riemann-masullo/pull/7535>. Contributor handle `szmikler`; created 2026-11-25T01:49:32Z, merged 2026-11-26T15:44:45Z; merge `1f2773c11e6d14b89c369bb6744e34e54a6358f5`. Full body read. It explicitly separates trace-class membership after grouping zeros into finite clusters from arbitrary individual-zero partial-sum convergence, and does not claim parameter-uniform trace-norm bounds. It reports compilation, lint/signature checks, and axiom checks by contributor/coordinator sessions, with an explicit model-assistance disclosure. None was replayed here.

### Independent review project with conditional closure hypotheses

Primary repository: <https://github.com/leochlon/music-of-the-primes-lean>, pinned at `65c57c6c8974431cc9b88a1877879e0d567f336b` (2026-11-24T16:41:05Z). The entire README and `ISSUES.md` lines 70–110 and 365–428 were read. The README identifies Hassana Labs as the project author and supplies its own citation. Result 4 retains residue exhaustion as a hypothesis; Result 5 separates analytic/nuclearity assembly conditions. Thus this source was not represented as an unconditional second proof of theta-image density. Its compiler receipts were described by the source but not replayed or all individually inspected here.

## Classical inputs actually opened

| Source | Exact locator | Actual reading | Recommended use |
|---|---|---|---|
| Rajan (1998), *Distribution of values of Hecke characters of infinite order* | Acta Arithmetica 85(3),279–291; DOI <https://doi.org/10.4064/aa-85-3-279-291>; original PDF <https://matwbn.icm.edu.pl/ksiazki/aa/aa85/aa8537.pdf> | Title/introduction and complete §1, pp. 280–283 | Fixed unitary Hecke completion, contragredient FE, normalization of norm twists, pole-cleared entire order one, Hadamard product, fixed-character local zero count. |
| McMullen (2023), *Advanced Complex Analysis* | Author notes, 30 November 2023; <https://people.math.harvard.edu/~ctm/home/text/class/harvard/213a/23/html/home/course/course.pdf>; Thm3.10 pp77–78 and Thm3.15 pp80–82 | Exact theorem/proof passages opened through web PDF; canonical-product/minimum-modulus chain also read | Jensen and Hadamard as known inputs. Direct file download returned403; no local PDF hash is invented. |
| NIST DLMF | <https://dlmf.nist.gov/5.11>, §5.11(i), Eq(5.11.1), sector condition | Exact displayed logarithmic Stirling formula and validity sector opened | Fixed-parameter real-axis gamma growth. §1.10 was opened as discovery but is not cited for Jensen. |
| Ramakrishnan–Valenza (1999), *Fourier Analysis on Number Fields* | Springer GTM186, DOI <https://doi.org/10.1007/978-1-4757-3085-2>; §7.4 pp.276–280, Lemma7-18 and Theorem7-19 | Original institutional-mirror PDF retrieved; the entire section, statements and displayed proofs, read from extracted text lines13342–13556 | Finite/completed distinction, absolute-convergence nonvanishing, Hecke continuation/FE and shifted norm-character poles. Earlier imported global zeta-integral proof chapters were not read. |

The original book's own §3.2.1, pp. 122–124, was read to determine its completion convention and shifted pole factors; pp. 326–327 were read for the spectral pole-clearance notation. These are direct source comparisons, not a substitute for the classical primary statements above.

## Discovery results not promoted to dependencies

Search returned recent OpenAI text citing Rajan for a specific cubic-Hecke application. It was used only to locate Rajan's original paper; the direct Rajan source was then opened. No theorem or proof from that application is imported. Student notes, secondary encyclopedic pages, document mirrors without needed provenance, and unrelated entire-function results were not used as mathematical dependencies. No comprehensive literature-absence claim is made.

## Reusable citation wording

A precise source sentence can say that the original spectral-basis proof has the identified projection/density gap, while a later pinned formalization gives an exact actual-theta synthesis repair with the corrected boundary orders. It should identify the source's reported checks and explicitly distinguish them from this paper's source-aware mathematical reading. The main theorem may still state the annihilator equality as a hypothesis.

For classical analytic facts, cite Rajan §1 and the exact McMullen/DLMF locators. Do not cite Masullo's notation \(L\) as if it were the finite Euler product, and do not replace a general imaginary norm twist's shifted pole factors with unshifted ones. The fixed-sector Green factorization is a short deduction from the paper's conditional Green theorem; it supplies the relevant continuity estimate directly and does not require a claim that all the later formal nuclearity dependencies were audited.

## Earlier reports credited at exact primary passages

A bounded search for the earlier Gaussian counterexample first reached the later project's `OUTSIDE_REPORTS.md`. Its source paragraphs (lines1–20) and exact projection/density entries (lines135 and150) were then read from the pinned repository. An initial overbroad output was truncated and was not counted as complete reading. The three primary repositories were fetched and pinned directly:

| Project | Pinned version and primary passage actually read | Credit boundary |
|---|---|---|
| Goyal audit project | <https://github.com/dvgyl/masullo-grh-proof-audit/tree/6bef19b576d804c6ef738e5b7499c5e3c6327747>; 21 November 2026; complete README; `paper/preprint.tex` lines1–47 and260–290; `paper/projection-supplement.tex` lines1–44 | The fixed-hyperplane Gaussian counterexample is in preprint lines275–278. The README credits model-generated analysis and direction by `dvgyl`/`deyvium`; the outside index identifies the director as Dev Goyal. The preprint carries no personal byline. No full audit or script rerun is claimed. |
| Eric Naslund's review project | <https://github.com/enaslund/rh-verification/tree/f7d53baf0d09c5557a4dcd85c6e8efa0a3822064>; 20 November 2026; complete README; `review/trace-formula-obstructions.tex` lines306–327; `review/proof-audit.tex` lines314–333 | Appendix A lines318–319 explicitly gives the derivative Gaussian. The README identifies Naslund as organizer/prompt author and discloses Codex/GPT Pro preparation. Only bounded local mathematical passages were read. |
| Refine Technologies, Inc. | <https://github.com/Refine-Technologies-Inc/music-of-primes-report-by-refine/tree/cb5ccc826fd18af9d60dda34bbbad9d417f1c067>; commit21 November 2026; `report.tex` lines1–45,56–100,178–200 | Issue4 lines187–193 gives the Gaussian example and explains why complements still leave actual-theta synthesis. The title page names the corporation and review harness; Ben Golub is associated by the outside index, not presented as a personal report byline. |

These precede the present audit and must be credited. The retrieved passages do not establish relative priority among the three reports. Source-disclosed model claims and verification claims remain reported provenance, not our own reproduction.

## Bounded analytic mechanism

The complete 256-line `BlaschkeFactorization.lean` and `StripReciprocal.lean` lines120–235 were read. The companion analytic note proves a one-generator approximation lemma and strong weighted multiplier convergence with explicit hypotheses. It retains the wider-strip margin and calls the residual factor bounded and zero-free, allowing singular boundary factors. A similarly named `StripMultiplier.lean` was read in full but concerns a different energy estimate; it is recorded as opened context, not as the imported Mellin multiplier theorem. Two Appendix-D files were searched for exact dependency names without locating them; they were not counted as full proof readings, and the import chase was stopped at the agreed boundary.
