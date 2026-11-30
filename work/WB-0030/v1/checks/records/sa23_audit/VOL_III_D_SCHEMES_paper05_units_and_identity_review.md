# Paper V: standalone units and identity reconciliation

Date: 29 November 2026. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode;
effort not exposed by the runtime; worker `/root/sa23_audit`.

The reviewed publication source is
`paper/VOL_III_D_SCHEMES_05_sga2_depth.tex`, SHA-256
`0426599b221e06b4ae87d6efb0355f4f9b321bdabcd353a3141bcde8ad00ade0`.
The parent passed its publication gate at 17:57 UTC, after the separate
mathematical readings and inspection of all nine final PDF pages. This record
concerns the eight generated units and full available source-identity
comparisons. It is not an additional blind reconstruction or a third whole-paper
reading.

## Actual reading and conversion checks

All eight generated statements and their complete proofs were read in this
run. The final source supplies the explicit Hausdorff analytic hypothesis and
the clarified path-component and relative-homotopy conventions. The units
replace manuscript macros by standard notation, give the cone and local-depth
definitions where needed, and include the categorical meaning of
parafactoriality with all module homomorphisms. Cross-references point only to
the other named units. Outside results have their bibliographical citations.

The first provisional harness exposed a conversion-only blank line inside a
display after an equation label was removed. That line was removed; no paper
mathematics changed. The polynomial unit additionally states, beside its proof,
that it is a polynomial form of Hartshorne's original power-series obstruction.
These final edits were reread. The final eight-unit harness builds with exit
code zero, no overfull boxes and no unresolved references or citations. Its
build metadata is preserved separately. A successful TeX build is a conversion
check, not a proof certificate.

| Unit | Scope of the source-aware check |
|---|---|
| `lemma-cone-local-invariants` | Compactness gives a cofinal uniform truncated-cone basis. Constant-sheaf comparison, the support sequence, direct-limit stalks and radial basepoints give the correct one-degree shifts. Connected finite links give the relative-connectivity criterion. |
| `lemma-six-vertex-torsion-complex` | All ten oriented boundaries were matched to the specified faces. Tree coordinates identify the integral cycle lattice. Elimination leaves one nonzero element of order two; the rank-ten rational argument kills the two-cycle kernel. No surface classification is assumed. |
| `theorem-finite-local-hurewicz-counterexample` | Suspension is simply connected; Mayer–Vietoris, Hurewicz and universal coefficients give the stated homotopy and cohomology groups. The added cone vertex makes dimension exactly four. Local fundamental-group vanishing is retained, and the next local cohomology is explicitly nonzero. |
| `theorem-finite-conical-depth-criterion` | Both directions, the last possible torsion group, the finite-generation use, the case n=3 and the degree shifts were checked. The theorem concerns finite connected links; no unsupported noncompact-cone extension is made. |
| `theorem-known-eyral-local-global` | Hausdorffness, combinatorial local finiteness, closed subcomplex, countable base and every local neighborhood condition are explicit. The analytic application also says Hausdorff. The unit cites Eyral's known theorem, not a new proof of it. |
| `proposition-polynomial-hartshorne-obstruction` | The four annihilation identities, including n=0 and characteristic two, toric injection, negative Laurent exponents and the Noetherian socle argument were checked. The polynomial ambient ring is retained and distinguished from the published power-series example. |
| `proposition-known-factorial-parafactorial-boundary` | The Noetherian local domain and dimension-two threshold are explicit. Known regular-local factoriality gives the stated corollary. Multiplication by t inverse, not just nonextension as an automorphism, proves failure of fullness for the category with all homomorphisms. |
| `theorem-known-complete-intersection-parafactoriality` | Both known SGA 2 conclusions are retained: dimension at least four for parafactoriality, and factorial localizations with local dimension at most three for the factoriality criterion. No characteristic, excellence or extra field hypothesis was inserted. |

## Identities, clauses and credit

The accompanying identity table preserves nineteen existing identities. Its
four core research identities were read as complete statements; the attached
SA22 proofs were also read. The original Polish proof file is not physically
attached, so only its full indexed statement and the current proof were read.
The remaining source records were compared at their complete available scope.
Where the ledger has only a fragment and the original dossier file is absent,
the table says so. It does not label that fragment as a recovered full proof.

Only `E:RESEARCH_SA22_run2:B:PM9` is equal as a whole to one new unit. The new
counterexample strengthens the earlier Polish theorem by specifying dimension
four and the next local cohomology group. The old SA22 local-Hurewicz proposition
combines that counterexample and the exact cone criterion; neither new unit
alone is equal to it. The first SA22 run's SGA 2 theorem combines a cofiniteness
refutation with two known positive parafactoriality/factoriality clauses. Its
two new units cover those clauses without a false whole-statement merge.

The original image `research_cache/Grothendieck_cote66_scan004.png` was directly
viewed. Its lower-half reminder reads “Questions dans SGA 1962”; it identifies
no exposé or conjecture. The archive question therefore remains a programme,
with only the specified published branches addressed. Scan 005 does not supply
this reminder. The theorem anchor is the opened published SGA 2 XIII §6.

The local-Hurewicz question's historical shorthand omitted the local
fundamental-group hypothesis. The current precise question retains that
hypothesis, n at least three, and the locally triangulable topological setting.
The counterexample refutes Conjecture A, not the whole collection of
Definitions 1/2 and Conjectures A–D, and not the undifferentiated archive
programme. The original editorial note already credits Hamm–Lê; no newness or
priority claim follows from our construction. The original Hamm–Lê chapter
was not newly opened by this worker.

Hartshorne's exact title is *Affine duality and cofiniteness*. A provisional
wording in this worker's identity note incorrectly substituted “cofinite
modules”; it was corrected against the original-page opening recorded by the
other worker. The existing source identity is preserved, and its historical
unverified audit is not relabelled as a fresh opening by this worker. The
current original Section 3 check belongs to `/root/ega_audit`.

The four explicit exclusions retain their distinct mathematical scope: the
different Hartshorne book; global ample-divisor Picard restriction; the
missing-star correction in a unit-sheaf sequence; and the broader relative
Cartier extension programme. The separately reported weak-Lefschetz work-list
item D11-51020 remains an underspecified neighboring formulation, not a new
local-Hurewicz identity.

## Stacks comparison and source-opening boundary

The complete attached statements and proofs of Tags 0G71, 0A6T, 0BDA and 0AG0
were read. The accompanying comparison table records their full statements
and exact proper roles. None is a whole match for any of the eight new units.
The old placements for the omnibus SA22 SGA 2 theorem and compound
local-Hurewicz proposition are resolved as `none` against a single Stacks
statement, with their separate clause renderings recorded. A bounded search
of the attached chapter text found no whole parafactorial, Hurewicz or
cofiniteness match; this is not a claim of novelty or an exhaustive literature
search.

This worker directly opened SGA 2 XIII 1.1, XIII §6 Definition 1 and Conjecture
A, and XI 3.13–3.14 with the displayed corollary proof. Eyral's conventions,
Proposition 1.9 with its proof, Definition 2.1, Proposition 2.2 and Theorem 2.4
were directly read; Theorem 2.4 is on printed page 828. This worker does not
claim another complete reading of Eyral's lengthy theorem proof, the original
Hatcher chapters, Petersen's proof, or Hartshorne's original article. Their
precise openings are the parent's and the other worker's separate records.

The main mathematical reconstruction was performed by `/root/ega_audit` from
the statement-only packet before the old proof was opened. Its exact event
and hypothesis attack are imported without changing their actor or scope.
The current finite-chain program was run by `/root`; its recorded computation
is supplementary to the algebraic topology proof. Reading its output here
does not constitute another run. Historical checks, these actual current
events, the source-aware unit readings, and the parent's PDF review remain
distinct.
