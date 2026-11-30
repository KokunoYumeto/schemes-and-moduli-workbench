# Paper VI: discrete formal smoothness of power-series rings

Date: 2026-11-29. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent `ega_audit`; the effort setting is not exposed by the runtime. This is an actual source/proof comparison. It is **not a statement-only independent reproof**: the reviewer had previously read the formal-exponential argument in SA23-A-03 during the meromorphic-functions audit and has now read all of `root_A12.tex`.

## Conclusion and attribution

For a field extension $K/k$ and a positive finite number of variables, the submitted power-series arguments are valid in the scopes recorded below. The characteristic-zero nonprojectivity assertion permits arbitrary coefficient extensions. In characteristic $p>0$, discrete formal smoothness of $K[[t_1,\ldots,t_n]]/k$ is equivalent to separability of $K/k$ and finiteness of the **absolute** degree $[K:K^p]$.

The same-coefficient-ring classification is an established theorem of Tanimoto (1984, Theorem 3.2), in the more general setting of arbitrary Noetherian coefficient rings. It must be cited and cannot be presented as a newly discovered criterion. The relative field-extension form is a short deduction from that theorem, the field-extension criterion, the finite-support obstruction, and a derivation adjustment. The proof in Paper VI follows that credited route. Its additional finite $p$-basis calculation applies the established lifting theorem EGA $0_{\mathrm{IV}}$, 21.2.7 and the established differential-basis assertion 21.2.5.

Grothendieck's original cote 22, scans 024–025, contains the nonsplitting argument based on the difference between a product and a direct sum. Credit for that argument belongs to Grothendieck. The nonprojectivity result requires an additional argument; nonsplitting of a submodule inclusion does not by itself prove nonprojectivity of the target. Paper VI states and proves the two assertions separately.

No search performed here certifies novelty of the unrestricted relative formulation or of any explicit witness. The comparison establishes the exact overlaps listed below, and distinguishes them from results not found in the units actually opened.

## Source receipts and actual reading scope

All external source copies remain in `research_cache/paper06_sources/`; no external article or manuscript transcription is reproduced in these deliverables.

| Source | Exact material opened | Finding and limit |
|---|---|---|
| SA23, `sections/root_A12.tex` | Entire file, lines 1–300, including statements and proofs A01–A09 | All submitted arguments were followed; the proof checks below are post-exposure checks. SHA256 `df876cf595c784ff4d46610644fb6d66c048435ba0f570064eac494653b34c96`. |
| Grothendieck, cote 22 | Attached transcriptions of scans 020 and 022–025; original institutional PDF scans 022–025 visually inspected; a 300-dpi crop of the scan023 inequality also inspected | Original PDF downloaded from `https://grothendieck.umontpellier.fr/22.pdf`, 13,133,716 bytes; SHA256 `4c0c0da024b937aafffc727d6fe192e42042d28ba6c42b3cad31e08ea8444c7b`. Scan020 original image was not inspected by this reviewer. |
| Tanimoto (1984) | Original Cambridge PDF; definition on p.164, §2 convention and Theorem 2.1/proof on pp.166–168, and Theorem 3.2/full printed proof on pp.170–171; surrounding §§1–2 also read in extracted text | Theorem 3.2 is exact same-ring classification. Original p.170 visually inspected to distinguish $n\geq1$ from faulty OCR. PDF SHA256 `57490e680c800a0591c04ae72aa12033bd417798fccbcb0ff3cdd618bdbb89f0`. Its proof cites Tanimoto (1983); that earlier original proof was not obtained. |
| Matsumura, §28, p.215 | OCR reproduction of the book text, including the remark after Example 2 and surrounding pp.213–219; publisher copyright and chapter metadata | The remark attributes the subject to Tanimoto [1], [2] and states the necessary same-field characteristic-$p$, finite-$p$-degree condition. It does not itself give the full iff in its wording. The original p.215 page image was not obtained. The stronger exact citation is Tanimoto1984 Theorem 3.2. |
| Tanimoto (1983) | Journal/DOI metadata and the explicit cross-references in Tanimoto1984 | Project Euclid's ordinary PDF/legacy routes returned a challenge page. The purported PDF was detected as HTML and renamed `Tanimoto1983.blocked.html`. No original theorem/proof read, no dependency recorded as independently opened. |
| EGA $0_{\mathrm{IV}}$, §19 | Attached primary French TeX: 19.3.1 and its following equivalence; 19.3.4 with lemma/proof; 19.3.5(ii) with proof; 19.6.1 and 19.6.5–19.6.5.1 with proofs | Discrete and adic meanings are distinguished; separable field extensions are exactly the discretely formally smooth ones; composition is applicable. File SHA256 `08fafaa8a1fda880a3db69689244db3de2a2a9494c6eceab04a09f2eb9eb189e`. |
| EGA $0_{\mathrm{IV}}$, §21 | 21.2.1–21.2.8 fully opened with proofs; 21.9.2–21.9.3 also opened with proofs | 21.2.7 is the existing general relative-Frobenius/$p$-basis lifting theorem; 21.2.5 gives ordinary differential bases. 21.9.3 concerns completed differentials. File SHA256 `7d368b23cda7ca5bb54114108197be32716ab74c7d6232a8d52271b1b446c15a`. Root independently opened 21.9.1–3; that is a separate event. |
| Stacks Project | Full attached units/proofs 031J, 031K, 0321, 0322 and 07P2; current public section pages 00TH and 031U also opened | 00TH and 031U are valid current **section** locators. Their absence from a theorem-unit extraction is not an obsolete-tag or source-error finding. Final citations appropriately use the more precise units. |
| Datta–Olander, arXiv v3 | Full TeX of the three comparison units and surrounding conventions, then actual v3 PDF pages20–21 and25; complete arguments read | Correct v3 numbers: **Lemma 3.31, Remark 3.32, Example 4.11**. TeX SHA256 `72138a7520994bf7eb0ef2b4c7dccea812610b3326082441bb04bf44cd8fb287`; PDF SHA256 `31b302a5b1477c0dce9c8d29e060c84e3d5f192fbe213107c588f42ca8264a25`. The PDF header expressly says arXiv:2512.00648v3, 15 December 2025. |
| Datta–Olander, published article | Publisher metadata and a search-service HTML extract; direct full publisher PDF/HTML retrieval was unavailable | Published version has different numbering: the earlier locators 3.33/3.34/4.8 must not be attributed to v3. Publication metadata is kept separate from the opened arXiv version. The published bibliography also differs, so identity of the two versions is not assumed. |

### Precise literature units

**Tanimoto1984 Theorem 3.2.** For a Noetherian ring $R$, formal smoothness of $R[[X_1,\ldots,X_n]]/R$ for some positive integer $n$, formal smoothness for every positive integer $n$, and the following condition are equivalent: $R$ has positive characteristic and, for every prime $q$ dividing that characteristic, (R/qR) is finite over its $q$th-power subring. His definition of smoothness in this paper is discrete formal smoothness without finite presentation. The original statement and its printed proof were opened; the proof's cited 1983 dependency was not independently reopened.

**Tanimoto1984 Theorem 2.1.** The coefficient subfield is D-finite: the residue-field extension is separable and its relative differential space has finite dimension. In characteristic zero the theorem describes the henselization by algebraic power series. In characteristic $p$ it gives the $A=A^p[l,x]$ condition with a quasi-coefficient field. These are substantial antecedents. This precise theorem does not, as written, state the unrestricted coefficient-extension versions of A04 or A08. That observation is about this unit's scope, not a priority conclusion.

**EGA21.2.7 and 21.2.5.** In the reduced $k$-algebra case used here, the required injectivity is that of $k\otimes_{k^p}B^p\to B$, and generation is by a $p$-basis over $kB^p$. This is a specialization of EGA's general relative-Frobenius statement, not a new lifting construction. The finite series assembly proves these hypotheses for the actual power-series algebra. The ordinary differential basis follows from 21.2.5, not from an assertion about completed differentials.

**Datta–Olander v3 Lemma 3.31.** Infinite-rank free modules over a positive-dimensional complete Noetherian local ring are not complete for its maximal-ideal topology. The proof explicitly constructs a Cauchy sequence with ever-expanding support. Paper VI's vector $(t,t^2,t^3,\ldots)$ is an explicit power-series instance of that mechanism. For several variables, the paper states a principal-$t_1$-adic instance; it does not identify that topology with the maximal-ideal topology.

**Datta–Olander v3 Remark 3.32.** For a non-$F$-finite field $k$ of characteristic $p$, the ordinary differential module of $k[t]_{(t)}\to k[[t]]$ is not projective. Its residue is zero, while its fraction-field localization is nonzero. The latter is detected by bounding the coefficient field of an element of the compositum with $p$th powers. The source map is a completion map. The finite-coefficient-field mechanism overlaps A07 explicitly; this unit is not the full arbitrary-$K/k$ classification.

**Datta–Olander v3 Example 4.11.** For $R=\mathbf Q[t]_{(t)}$, the ordinary completion differential module is not projective: its residue is zero and its fraction-field differential space is nonzero. The unit does not state the arbitrary coefficient-extension A04. Again, it is a completion map rather than the coefficient-field map. The paper's bounded-nil lifting properties are not silently substituted for ordinary formal smoothness.

## Item-level proof checks

| Item | Source locator | Actual check and conclusion |
|---|---|---|
| SA23-A-01 | Statement10–14, proof15–28 | Formal smoothness gives projectivity of ordinary Ω for arbitrary rank; the retract lifting argument is valid. The projectivity assertion is already Stacks031J. No finite-presentation or completed-module conclusion is imported. |
| SA23-A-02 | Statement30–34, proof35–40 | A split embedding into a free module proves that projective modules over a principal-adically separated ring remain separated. Coordinatewise intersection suffices; finite generation is unnecessary. |
| SA23-A-03 | Statement44–47, proof48–65 | The formal exponential is transcendental over (K(t)) in characteristic zero. Differentiation of a monic minimal polynomial forces a nonzero rational function to satisfy $a'_0=d a_0$; polynomial degrees contradict this. This proof was previously seen. |
| SA23-A-04 | Statement67–74, proof75–111 | The Taylor remainder gives η=dexp(t)-exp(t)dt in every $t^NΩ$. A derivation of the fraction field kills $K,t_1,…,t_n$ and sends exp(t1) to1, detecting nonzero η. Independence of the other variables over (K($t_1$)) validates the several-variable case. The separation lemma then rules out projectivity without a restriction on $\Omega_{K/k}$. |
| SA23-A-05 | Lines113–125 | The zero-variable boundary is correct: the algebra is the coefficient field, whose differential space is a free vector space, and characteristic-zero field extensions are formally smooth. It does not settle the ambiguous original handwritten sign. |
| SA23-A-06 | Statement129–133, proof134–162 | A hypothetical split embedding of $\Omega_{A/k}$ into a free module stays injective modulo the maximal ideal. Infinitely many coefficient differentials yield coordinates outside every finite support with unit values. A triangular series has nonzero values in all these coordinates. Finite truncations suffice; continuity of arbitrary module-valued derivations is not assumed. This is a separate nonprojectivity proof, not an inference solely from nonsplitting. |
| SA23-A-07 | Statement164–168, proof169–210 | $K^p$-linearly independent $a_i\in k$ exist when $[kK^p:K^p]=\infty$. For $f=\sum a_i t^{pi}$, (df) lies in every principal filtration step. The equality (KF^p=\bigcup E_0($t^p$)), with finite $K^p\subset E_0\subset K$, is proved in both directions. The coefficient independence excludes f from this union. The $p$-basis kernel formula then proves $df\ne0$. A one-variable retract handles failure of smoothness in several variables. |
| SA23-A-08 | Statement212–224, proof225–276 | The submitted direct proof is valid: retract gives separability; infinite absolute rank is covered by either the infinite relative differential obstruction or the remaining base-generated $p$-degree obstruction; the finite positive assembly works. For publication, the same-field iff must be cited as Tanimoto's theorem. Paper VI instead derives the relative criterion using finite coefficient-map splitting and a derivation adjustment, and separately verifies EGA's positive hypotheses. |
| SA23-A-09 | Statement278–288, proof289–300 | $k=K=\mathbf F_p(s_1,s_2,\ldots)$ has empty relative $p$-basis and infinite absolute $p$-degree. It is a valid counterexample to an unrestricted finite-relative-basis criterion. Over a perfect base every field extension is separable and $kK^p=K^p$, so the positive perfect-base assertion is valid. |

### Separate coefficient-map result

For $A=K[[t_1,\ldots,t_n]]$, $n\geq1$, the map

\[
A\otimes_K\Omega_{K/k}\longrightarrow\Omega_{A/k}
\]

is injective for every field extension and has an $A$-linear left inverse exactly when $\Omega_{K/k}$ has finite $K$-dimension. Coordinate derivations of $K$ extend coefficientwise into $A$, proving injectivity; a finite set of them gives the retraction in finite dimension. In infinite dimension, a proposed retraction gives a derivation into a direct sum. Excluding the finite support of $D(t_1)$ and earlier coefficient vectors recursively produces a triangular series whose derivative has infinitely many nonzero coordinates. This is a completed presentation of the argument already in the archive, not a new priority claim.

The exact relative-to-$k$ lifting assertion is also checked. Set $M=A\otimes_K\Omega_{K/k}$ and equip $C=A\oplus M$ with square-zero multiplication and the $K$-structure $c\mapsto(c,dc)$. Projection to $A$ admits the $k$-section $a\mapsto(a,0)$. A $K$-section is equivalent to a derivation $A\to M$ extending $d_{K/k}$, and hence to the prohibited left inverse. This gives the specific lifting test required by the relative assertion in scan024.

### Derivation adjustment and the free-Ω boundary

If $A/k$ is formally smooth and the coefficient differential map splits, any $k$-algebra lift of a $K$-algebra map can be corrected to respect $K$. The difference of its coefficient map from the prescribed coefficient map is a $k$-derivation into the square-zero ideal. The left inverse extends that derivation to $A$; adding it to the lift yields a $K$-algebra lift. The module structure on the square-zero ideal is well-defined through the quotient map. This verifies the short relative reduction used in Paper VI.

Projectivity of Ω is not alone a sufficient condition. With $k=\mathbf F_p(s)$, $K=\mathbf F_p(u)$, $u^p=s$, and $A=K[[t]]$, the ordinary module is $Adu\oplus Adt$: (u,t) is a $p$-basis and $k\subset A^p$. Nevertheless $A/k$ is not formally smooth because its coefficient-field retract is inseparable. The example uses the differential conclusion of EGA21.2.5 without incorrectly inferring the injective relative-Frobenius hypothesis of21.2.7.

## Historical reading of cote22

The institutional PDF matches the supplied leaf numbering: scan022 is manuscript p.21, scan023 p.22, scan024 p.23, and scan025 p.24. Scans022–025 were inspected as images, not merely inferred from the transcription.

Scan022 contains visible insertions and substantial cancellation. The perfect-base discussion and the inserted broader separable-extension discussion must be distinguished. Under a perfect base the finite-relative-basis assertion is correct. Under an arbitrary imperfect base, separability plus finite relative rank does not suffice: the absolute $p$-degree condition is needed. The deleted discussion itself mentions finiteness over $K^p$; the record must not erase the author's revisions and convert the page into one unqualified settled assertion.

The sign in scan023 remains paleographically uncertain between $>0$ and \(\geq0\), even after inspection of the 300-dpi crop. Record both readings. The positive-dimensional assertion is valid; a version including fields has the zero-variable counterexample. This is a conditional assessment of the readings, not certification of an original typographical error.

Scans024–025 visibly state and develop the coefficient-map nonsplitting problem with an infinite relative differential space, $n>0$, a finite-support reduction, and the product/direct-sum distinction. Paper VI now also prints the explicit square-zero extension realizing the relative lifting failure. These are distinct clauses, even though the extension is a short consequence of nonsplitting.

## Search and access limits

Searches covered primary arXiv material, the Cambridge journal/book records, the original institutional manuscript host, the Stacks Project, author/journal search leads, ECCC, and Hexagon. The useful exact matches were Tanimoto1984 and Datta–Olander v3; ECCC searches produced no relevant formal-smoothness result, and the Hexagon searches produced no matching power-series classification. These negative search results are not exhaustive absence or novelty certifications. The original1983 Tanimoto paper and Matsumura p.215 page image remain access limits, neither of which blocks the exact1984 theorem citation used in Paper VI.

## References and exact source addresses

Datta, R., & Olander, N. (2025). *A characteristic p analog of formal lifting properties* (arXiv:2512.00648v3; 15 December 2025). https://arxiv.org/abs/2512.00648v3. Actual comparison numbers are Lemma 3.31, Remark 3.32, and Example 4.11. Published metadata: *International Mathematics Research Notices,2026*(15),rnag167; https://doi.org/10.1093/imrn/rnag167. The versions are kept distinct.

Grothendieck, A. (n.d.). *Montpellier manuscripts, cote22*, scans020 and022–025. https://grothendieck.umontpellier.fr/22.pdf.

Grothendieck, A., & Dieudonné, J. (1964). Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas, première partie. *Publications Mathématiques de l'IHÉS,20*,5–259. https://doi.org/10.1007/BF02684747.

Matsumura, H. (1989). *Commutative ring theory* (M.Reid, Trans.; corrected paperback ed.; Cambridge Studies in Advanced Mathematics8). Cambridge University Press. Chapter10, §28, p.215. Chapter DOI https://doi.org/10.1017/CBO9781139171762.013. First English publication1986; the corrected paperback year1989 is used here. Primary page image not opened; this reference is a corroborating bibliographic lead, not the final exact-theorem dependency.

Tanimoto, H. (1983). Some characterizations of smoothness. *Journal of Mathematics of Kyoto University,23*(4),695–706. https://doi.org/10.1215/kjm/1250521430. Metadata and indirect use in1984 verified; original theorem/proof unopened.

Tanimoto, H. (1984). Smoothness of Noetherian rings. *Nagoya Mathematical Journal,95*,163–179. https://doi.org/10.1017/S002776300002105X. Original PDF: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/718C986ACD986063EC09D57EF6C68A84/S002776300002105Xa.pdf/smoothness-of-noetherian-rings.pdf.

The Stacks Project Authors. (2026). *The Stacks Project*. https://stacks.math.columbia.edu. Exact opened units031J,031K,0321,0322,07P2; valid section locators00TH and031U.

The companion TSV records the actual individual events. The separate two-pass record identifies the manuscript hashes reviewed. No human review or formal verification is claimed.


## Final A09 coverage supplement

The final Paper VI corollary also explicitly states that, for $k=K=\mathbf F_p(s_1,s_2,\ldots)$, the power-series variables alone do not form a relative p-basis over k. This added clause was checked at source SHA256 `b9b9219ee40244a01c82cd721e3936f485412301a4e8dbe16713b09aa025c05f`. The nonzero differential $d(\sum s_i t_1^{pi})$ survives the other-variable inclusion by retraction. All coordinate partial derivations kill it, so it cannot be in the span of the $dt_j$. The differential-basis consequence of EGA21.2.5 excludes the asserted relative p-basis. This is the precise additional source clause, not merely a restatement of nonsmoothness.
