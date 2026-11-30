# Paper XII: discriminant source and credit audit

## Auditor and present scope

29 November 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent `ega_audit`; effort setting not exposed. This is a source-aware audit, not a blind reconstruction or human/formal verification. No manuscript or central inventory has been edited. External sources and image extractions are retained only in `research_cache/paper12/`.

The initial source reading was recorded before the 22:10 UTC checkpoint; the original-source comparison and receipt-backed computations below were completed subsequently on the same date. This record now includes those completed checks. It does not represent a manuscript review.

## Complete attached source

All 127 lines of `source/returns/RESEARCH_SA23/RESEARCH_SA23/sections/geometry_E.tex` were read, including both examples, the Hodge-line argument, and the final fibrewise-nonzero and degree-one boundaries. SHA-256: `3a7130f3827d15225464e54631246c7cc42af95e99fb0ed336b4800d7fc930fa`.

The four source units are `geo-E-normalization` (explicitly known), `geo-E-relative`, `geo-E-conic`, and `geo-E-cubic`. Their exact statements and proofs pass at their stated scope, subject to the credit refinements below. The relative result is a globalization of a known integral invariant; a published primary formulation of the entire line-bundle construction has now also been found.

The complete current canonical objects `C-SA23-ega-029` and `C-SA23-ega-030` were read from the reconstructed source cache. Their linked items distinguish the elliptic equation weight (`SA23-148`), coefficient degree (`149`), smoothness criterion (`150`), and negative equation twist (`151`). The nearby arbitrary-generator adjunction morphism (`147`) is a separate statement, not automatically settled by the smooth cubic calculation.

## Original archive comparison and authorship

The complete current transcriptions `23_scan005.tex` and `23_scan006.tex` were read. Their hashes are respectively `3e30301586a55e13f75ab58d75d8e0d9c74900bcea2bff2c02d0946f268e62c7` and `6b1e3875aa9a9add751456f4ddb68d99b302cdb6da9b00e1175b1f9d6ee3b782`.

The original institutional cote 23 PDF was already cached at `research_cache/paper09/Grothendieck_cote23.pdf`, SHA-256 `4e34450a12349194215f837a7d683c4fc45255ebd60a69ffa09dd5ff12420a6c`. Both physical pages 5–6, with manuscript footer numbers 4–5, were rendered and actually viewed in this audit. New image hashes:

- Scan 005: `1026c7212b3f2e678c610bd06dd437318d868a304c320141922e8582f35515ce`.
- Scan 006: `cbdf601f32656eef74674a6eea9b28ce8b8701fffe4465e838d15b33b3ed4030`.

The repeated coefficient exponent on scan 006 is visibly the product `(k−1)(r+1)`, not the corrected `(r+1)(k−1)^r`. The page also records changes of duals and a doubtful final equation twist. The mathematically correct map is `π* M ⊗ O(−d) → O`; this follows directly from a map `M → Sym^d E` under the quotient-Proj convention. Mathematical correction of that sign does not authorize silent emendation of the original uncertain ink.

Neither inspected page supplies a signature or date identifying its working hand. The canonical records explicitly qualify the author as Grothendieck or an unattributed working hand. Supported wording is **unsigned notes in the Grothendieck archive**. An unqualified signed-author claim is not established by these sources.

Scan 005 gives `det E ≅ L^5` and `M ≅ L^6`, with `L` the tangent-line convention. For a smooth cubic, the Hodge line is `Λ ≅ det E ⊗ M^−1 ≅ L^−1`; confusing `Λ` with `L` would reverse the weight.

## Demazure: exact known integral theorem

Primary publisher source: Michel Demazure, *Résultant, discriminant*, *L’Enseignement Mathématique*, 58(3–4), 333–373 (2012), DOI `10.4171/LEM/58-3-5`. The publisher issue metadata and original article were opened. Local PDF SHA-256: `6f0508d7c1a0d4e6c64eeb79fd1d9ae8116e72d863bc1683b4e64267ea225461`; URL and retrieval receipt are beside `Demazure2012.pdf`. An exact-title search for a machine-readable original did not find one; the publisher PDF was used.

The complete relevant units and proofs were read in the text extraction:

| Unit | Printed pages / local text | Exact use |
|---|---|---|
| §5 setup, critical-zero scholie, Proposition 10 | 357–359; lines 1055–1140 | Critical zeros include the equation itself and all derivatives; a finite field extension suffices. |
| Lemmas 9–11 | 360–362; lines 1175–1275 | Exact positive content of the universal derivative resultant. |
| Definition 4 and Examples 3, 6 | 362–363; lines 1276–1323 | Integral normalization; one-variable value; quadratic determinant or half-determinant. |
| Proposition 11(a–e), complete proof | 363–364; lines 1325–1383 | Arbitrary coefficient base change, scaling, and every square matrix, including noninvertible matrices. |
| Proposition 12, Proposition 13, Lemma 12 and complete joint proof | 365–366; lines 1410–1472 | Vanishing iff a nontrivial critical zero exists, in every characteristic. |

With `N` variables, `d≥2`, write `a=((d−1)^N−(−1)^N)/d`, `D=N(d−1)^(N−1)`, and `w=d(d−1)^(N−1)`. The known integral identity is `Res(∂F)=d^a Disc(F)`. The universal division occurs over the integer coefficient ring before specialization. The resulting coefficient polynomial is primitive, has degree `D`, and satisfies `Disc(F∘g)=det(g)^w Disc(F)` over every commutative ring. These theorems should be cited, not reproved as present work.

The sign is fixed by the normalized resultant and division by its positive content. Merely saying that a polynomial is primitive would not fix its sign. Demazure's convention gives the negative of the usual binary quadratic discriminant, but the ternary quadratic formula in the attached source has exactly his convention.

## Saito: exact all-ring smooth-divisor formulation

The original arXiv `1110.1717v2` source was fetched and opened at `research_cache/paper12/Saito1110.1717v2/main.tex`, SHA-256 `2b9575d98db7e3aeecd6170b394bf916bebcd76b302e053194f99a66ea383efc`. The archive receipt has SHA `bc24abdbc02942df4d42f78653926f219b26f9fcbba2a6244402f0f4db8536f6`.

Read the complete §2 setup and normalization, the cited Proposition 2.3, the transformation formulas, and the universal-family setup (lines 540–754). Proposition 2.3, lines 646–655, credits Demazure and states invertibility of the divided discriminant over any commutative ring precisely for a **smooth divisor** in the associated projective space. This supplies the known all-base local criterion. Its parameter is `N=n+2` with `n≥0`, so it covers `N≥2`; Demazure's one-variable example supplies the remaining boundary.

No theorem about determinant characters of étale cohomology or geometric irreducibility in exceptional characteristic has been used or checked here. The manuscript should cite only the actual normalization and smooth-divisor units opened.

The complete plane-cubic subsection was subsequently read at original TeX lines 2307–2423. Saito identifies the normalized divided discriminant of the universal plane cubic with **the negative of the classical Weierstrass discriminant of its associated Jacobian**, under his compatible invariant normalization. There is no additional numerical factor. His Fermat specialization gives `Disc(x³+y³+z³)=3^9` and `Δ=−3^9`. His Jacobian construction is credited to Artin, Rodriguez-Villegas, and Tate, *On the Jacobians of plane cubics* (2005); that paper has not itself been opened in this audit, so the comparison is cited through the exact opened Saito subsection. The negative sign does not change the twelfth-power Hodge line or the unit criterion.

A separate algebraic check was preserved before further source expansion: for the universal Weierstrass equation `F=y²z+a1xyz+a3yz²−x³−a2x²z−a4xz²−a6z³`, write `b2=a1²+4a2`, `b4=a1a3+2a4`, and `b6=a3²+4a6`. Factoring `F_y=z(2y+a1x+a3z)` and eliminating its linear factor reduces the derivative resultant to `9 Res(p,q)/4`, with binary quadratics `p=−6x²−b2xz−b4z²`, `q=−b2x²−4b4xz−3b6z²`. The normalization divisor is 27. A direct 4-by-4 Sylvester determinant gives `Res(p,q)/12=−(c4³−c6²)/1728`, where `c4=b2²−24b4` and `c6=−b2³+36b2b4−216b6`. The calculation first takes place over the rational coefficient ring and verifies equality of the resulting integral coefficient polynomials, so it does not divide by 2 or 3 in the final base. The explicit example `y²z+yz²=x³−7z³` gives `Δ=−3^9`. This independently checks the normalization convention after source exposure; the known theorem remains Saito's cited input.

## Whole line-bundle construction already stated by Mordant

Thomas Mordant's Paris-Saclay doctoral thesis, *Griffiths-Kato heights of pencils of projective varieties*, defended 6 April 2023, contains the full relative formulation in Definition and Proposition **6.2.7**, printed pp. 91–92. The institutional PDF and title page were opened; the complete statement, its local normalization, property (2), and the following proof sentence were read. The text says only that the proof is straightforward. Local file `Mordant2023_thesis.pdf`, SHA-256 `7d13cd837101c71266ee2c14f314d116ae9f292e598006b0a6728b46852c845c`; text lines 6140–6245 cover setup and the whole relevant unit.

For a section of `Sym^d(E∨)⊗M` over any scheme, property (1) gives the discriminant section in `M^D⊗(det E)^−w`. Substitute `E_thesis=E_ours∨` and `M_thesis=M_ours^−1`: this is exactly `M_ours^−D⊗(det E_ours)^w`. It imposes no subbundle restriction for **formation**. Thus the whole relative construction is known; a short convention translation is appropriate.

**Scope defect to retain:** property (2) states the smoothness interpretation without explicitly excluding the zero fibre equation. Literally, the zero equation defines all of projective space, which is smooth, while the discriminant is zero. Therefore use property (1) for the known construction and the corrected nonzero-fibre/smooth-divisor scope for the smoothness equivalence. This does not invalidate the construction. The parent was notified before drafting it as a known input.

The corresponding original arXiv source has now been fetched and read: Thomas Mordant, *Griffiths heights and pencils of hypersurfaces*, `2212.11019v3`, dated 20 December 2024 on the PDF title page. This title differs from the thesis title. The whole relevant subsection and supplied argument were read at `Mordant2212.11019v3/main.tex`, lines 5071–5150; the line-bundle statement is Definition and Proposition **6.2.7(1)**, lines 5123–5135, printed **p. 89**. Property (2) continues on p. 90 and retains the same missing zero-equation qualification. The proof consists of the same short assertion that it follows directly; no unwritten proof is described as supplied. The original TeX SHA-256 is `5aef17fb99e95849c5661b13dc564901bedb6f8eb365f17d386a47c772b9440e`; the PDF SHA-256 is `f38488ba6a342c10f4e269fa68af9370c991629309c5f3a18bce51e0af3a05ff`. The versioned preprint is the preferred exact citation. The author's institutional research page reports acceptance in *Mémoires de la Société Mathématique de France*, but no final volume/page metadata is inferred here.

## Exact Stacks inputs freshly opened

Every unit in this table was read with its complete supplied proof; an omitted proof remains recorded as omitted, not as a newly completed proof.

| Tag | Pinned source locator | Scope needed here |
|---|---|---|
| 0FMH | `derham.tex` 1376–1417 | Euler sequence over an arbitrary coefficient ring; its explicit maps glue functorially in the projective-bundle convention. |
| 01XT | `coherent.tex` 1603–1843 | All cohomology of `O(d)` on projective space over any ring; in particular `H^0(P²,O)=R` and `H^0(P²,O(−3))=H^1(P²,O(−3))=0`. |
| 06AA | `morphisms.tex` 7428–7455 | Short conormal sequence for an immersion whose source is smooth over the base. |
| 0B3P | `divisors.tex` 2701–2711 | Conormal line of an effective Cartier divisor is its ideal restricted to it. |
| 062Y | `divisors.tex` 4190–4291 | Locally principal subscheme of a flat finitely presented ambient space, Cartier in each fibre, is a relative effective Cartier divisor and is flat over the base. |
| 056Q | `divisors.tex` 3947–3977 | Such relative Cartier divisors remain Cartier after arbitrary base change. |
| 01E8 | `cohomology.tex` 13842–13889 | Projection formula with a finite locally free base sheaf, for arbitrary ringed spaces. |

The subbundle condition makes the defining form nonzero over every residue field. Each projective-space fibre is integral, so the equation gives a Cartier divisor there (possibly empty when `N=1`). Tag 062Y then supplies flatness and Cartierness over the whole arbitrary base without a Noetherian hypothesis. The section also gives local finite presentation. Smoothness can alternatively be obtained directly on charts with an invertible derivative. These are two valid routes; one should cite the known criterion rather than print both full proofs.

For a smooth cubic, the Euler and conormal sequences give `Ω¹_X/S ≅ p^*(det E⊗M^−1)`. Projective cohomology applied to the defining exact sequence gives `p_*O_X=O_S`, and the projection formula gives `p_*Ω¹_X/S ≅ det E⊗M^−1`. Hence `D=w=12` identifies the discriminant line with `Λ^12`. These deductions respect arbitrary bases and the quotient convention. The line calculation requires no chosen section of the smooth cubic; a section is used only when comparing with the archival tangent line at that section.

More explicitly, in the quotient convention the Euler sequence gives `det Ω¹_{P(E)/S}=O(−3)⊗π^*det E`. The conormal line of the cubic is `O_X(−3)⊗p^*M`, so taking determinants of the smooth conormal sequence cancels `O_X(−3)` and leaves `p^*(det E⊗M^−1)`. The vanishing of the zeroth and first cohomology of `O(−3)` on relative projective planes shows that `O_S→p_*O_X` is an isomorphism, locally on every affine base and therefore globally. The projection formula yields the asserted Hodge line with its natural identifications. No fibrewise argument is silently substituted for an isomorphism over a nonreduced base.

## Low-dimensional and degenerate cases

- `N=1,d≥2`: Demazure explicitly gives `Disc(cX^d)=c`. Here `D=1,w=d`. An invertible subbundle of the rank-one bundle `E^d` is an isomorphism; the hypersurface is empty and the discriminant section generates. This case should not be silently excluded by a citation using `N≥2`.
- `d=1`: treat independently. A fibrewise nonzero linear equation gives a smooth relative hyperplane; the singular parameter locus is empty. Set the relevant discriminant invariant to `1` by convention rather than extending expressions involving `0^0`.
- Zero equation without the subbundle condition: it defines the smooth ambient projective space but has zero discriminant. The smoothness statement must retain its hypersurface/nonzero-fibre hypothesis.
- A nonzero global section over a ring need not generate a line bundle. The required condition is a unit in every local trivialization, equivalently nonzero in every residue field.
- The discriminant section's vanishing need not define an effective Cartier divisor on an arbitrary chosen base: the section may vanish identically or be a zerodivisor. No such extra assertion is implied by the line-bundle construction.

## Busé–Jouanolou comparison and narrowly identified slips

Fetched original arXiv `1210.4697v1`, `BuseJouanolou1210.4697v1/main.tex`, SHA-256 `d15fc5bb44482ba136707a5284675ebfbc9d277abe0b25e368b65e4a9347501a`. Read Definition 4.6, Proposition 4.7 with proof, and Proposition 4.13 with proof. These corroborate the same integral normalization, coefficient degree, and arbitrary-matrix character. No final journal metadata or complete-paper verification is asserted.

Two displayed proof slips are exact in this v1 source. At line 2080 the recurrence for `a(n,d)+a(n−1,d)` incorrectly has an extra outer `d` exponent; the correct value is `(d−1)^(n−1)`. At line 2203 the gradient row is multiplied by `det(φ)` rather than the matrix `φ`. The following resultant identity uses the correct determinant power, and Demazure's independent published proof establishes the valid theorem. These are local proof-text corrections, not counterexamples to the propositions. The source files were not modified.

## Fresh computation checks

The complete 26-line source program `geometry_discriminant.py` was read and freshly rerun at 22:13:53 UTC. It returned zero and confirmed the symbolic ternary quadratic discriminant, emptiness of all three characteristic-two geometric singular charts, and Fermat cubic scaling. The receipt records script SHA-256 `cb1cdaa7a516c555b582cbe6c1371d033df75f2fedab15246a4b62fe54fc01ff` and output SHA-256 `c5a040b5abf41b2e39a7f846e41b0f3efeea80178838adb048fe5644d721adfc`. The run is distinct from any inherited computation.

A separate source-aware implementation was written as `VOL_III_D_SCHEMES_PAPER12_COMPUTATION_CHECKS.py` and executed at 22:13:53–54 UTC. It uses a six-term Leibniz determinant, explicit polynomial ideal certificates for the three singular charts, and an exhaustive matrix calculation over the two-element field. All **32,768** pairs of a ternary quadratic and a 3-by-3 matrix over that field satisfy the predicted covariance; singular matrices are included. The explicit ideal certificates hold over the polynomial ring before reduction, so they establish geometric emptiness after every extension of the two-element field, rather than merely absence of rational singular points. The script additionally confirms Fermat cubic scaling and the archival line exponent. Its SHA-256 is `4bf42098f812fd4768095529603deace727b192d2fc97db6cfc415ce8b976602`; output SHA-256 is `1fba0ef2af3d6a30bd7fd1efbaa85173e05f9e34f989ae7d928bd09e08afd173`. The implementation is independent code after source exposure, not a blind proof of the general theorem.

The numerical conventions are explicit: for `x²+yz`, the integral Hessian determinant is `−2` and the integral divided discriminant is `−1`, which becomes `1` in characteristic two. For `λ(x³+y³+z³)`, the derivative resultant is `3^12 λ^12`, its normalizing divisor is `3^3`, and the discriminant is `3^9 λ^12`. This disproves the archival coefficient degree six and confirms degree twelve. For the archival cubic line, `−6D+5w=−12`.

These computations check the stated examples and finite specializations. The arbitrary-base theorem rests on the exact primary references, not on the finite enumeration.

The independent Weierstrass-normalization check ran at 22:22:35 UTC and returned zero. Its script is `VOL_III_D_SCHEMES_PAPER12_WEIERSTRASS_CHECK.py`, SHA-256 `687d892e7905f961d27813474f6992bdefdb8d5043a78f6cee3c3eeef18d884e`; its output SHA-256 is `4b33295c58a4be337037bb2bdfd4e9fd27b3529f578da26a4ef70f534af0fdfc`. The adjacent receipt gives its actual time and scope. The check resolves the sign/constant question; it is not a substitute for the general discriminant theorem.

## Focused contemporary half-discriminant comparison

The already cached primary source of Michel Hua, *Énoncés des notes de travail de Grothendieck démontrés en Lean 4, et questions ouvertes*, Hexagon `2611.00125v3`, was opened at its title/author/date and at the relevant complete mathematical units. In `part21.tex`, lines 918–936, the odd-rank universal polar determinant is divided by 2 over the integer coefficient ring before arbitrary specialization. The supplied proof was read in full; it correctly uses an integral skew-symmetric lift before reduction modulo two. The following remark credits Conrad's Proposition C.1.4 and the independent historical work of Kneser and Grothendieck. That Conrad unit is a lead here, not a separately opened dependency.

In `part24.tex`, lines 192–211, the full icosahedral-quadric example and its proof were read, including the same ternary half-determinant formula and its value one for the example there. These results overlap the quadratic normalization specialization. They do not state the whole arbitrary-degree relative discriminant formation. The TeX gives links to Lean results; this audit did not open, compile, or verify those Lean files and makes no independent formal-verification claim. The respective source hashes are `5b0b83be0e477b4c13aa6cbee05a70b242917ef733902e3e49c5b31b394c85b2` for part 21 and `ae1a6d59abca3f8fd64d0d0f135cf0942944d87026d2dfbd29c1faafa991ac71` for part 24. These are credit/context comparisons, not additional prerequisites for the paper's mathematical argument.

## Literature and final scope

The companion `VOL_III_D_SCHEMES_PAPER12_LITERATURE_LOG.md` records query-level coverage of attached sources, publisher/author material, arXiv, ECCC, Hexagon, and recent AI mathematics. Search snippets and abstracts are distinguished from opened proof units. No exhaustive novelty or nonoverlap claim is made.

The source/credit gate is complete for the four supplied units: the integral invariant and the whole line-bundle formation are known and should be cited; the all-ring smooth-divisor criterion is known; the plane-cubic Hodge identification is a short application of the opened Euler, conormal, cohomology, and projection-formula inputs. The characteristic-two conic and cubic degree examples have both symbolic and independent finite checks. A complete manuscript reading remains a separate future event.
