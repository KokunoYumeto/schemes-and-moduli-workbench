# Paper XX native proposal

This stage contains twelve complete native mathematical units, accepted by
root at their exact current hashes. It is a proposal for integration, not a
claim that the 222-unit upstream build has run. No central record, index,
canonical native unit, paper or source file was changed by this exporter.

## Identity and mathematical transfer

Every `same_as` field is empty. The only label/kind change is paper
`corollary-free-general-linear` to native `lemma-free-general-linear`; its
relationship to Stacks 06PH is `special_case_of`. Its original paper EID is
preserved. All twelve statements and proofs are complete native units, with
known object classifications and outside theorems cited by exact deduction.
No unit directs the reader to a paper or repository proof.

Main A depends on the native structure-group lemma and the separately proved
finite nonflat example; the example does not depend on A. Main D depends on
main C. These are the only three native proof edges. General-site B and its
finite-Galois supplement retain their distinct hypotheses and conclusions.
Main C retains unital algebra maps, faithful flatness and the empty-base edge.
Main D retains all arrows, their pullback direction, contracted-product
addition and the perfect-field polynomial basis.

The metadata-only rigidity credit is copied exactly from the accepted
addendum, which compares Aut_L=1 to universal automorphism-sheaf triviality.
It makes no ordering assertion for arbitrary geometric-field-only tests.
The V2 historical metadata and all original/later reconstruction seals remain
unchanged. No native TeX byte was changed after root's final acceptance.

## Files consumed by the upstream assembly

`VOL_III_D_SCHEMES_20_native_mapping.json` is a JSON list identical to the TSV row
dictionaries. `effective_staged_path` is absolute; `unit_file` is canonical
relative to deliverables. `VOL_III_D_SCHEMES_20_native_order.txt` contains twelve plain
labels in an order that puts every local dependency first. The separate
`VOL_III_D_SCHEMES_20_native_unit_paths.txt` supplies the corresponding canonical paths.
There are no additional equation or item anchors: exactly one primary label
per unit, twelve in total. Native cross-unit references use those labels;
upstream Stacks references use their full chapter-prefixed long labels.

The plain SHA256SUMS manifest uses paths relative to this stage. It excludes
itself and the seal JSON to avoid circular hashing. The seal JSON includes
that manifest and every other payload file, while its own hash is reported
separately. Every sealed file has mode 0444. The seal JSON can be used as the
assembly receipt.

## Bibliography preservation

Only `checks/stacks_units/moduli/moduli.bib` has entries: HallRydh2019Hom,
HeinlothSchmitt2010 and OpenMathsQuotients2026. Each complete entry, including
scoped verification and AI attribution, is copied byte-for-byte from the
accepted paper bibliography. The other five chapter bibliography files are
explicit empty append inputs for the assembly. None may replace an existing
canonical chapter bibliography. In particular, the accepted groupoids
bibliography remains unchanged.

## Checks and exposure boundary

The twelve native checks are exactly the root's already recorded source-aware
adaptation checks, bound by accepted unit hash. This exporter creates no
duplicate native proof events. The eight prior-main event rows only
materialize the four original statement-only reconstructions and four later
source-aware comparisons already sealed before this stage. B's two
supplements are included in B, not counted separately. Structural validation
is recorded separately and is not presented as mathematical proof checking.

The original four and later five immutable records were rehashed and their
0444 modes verified unchanged. Full read scopes, source hashes, text-transfer
descriptions, exact dependencies and root event bindings are in the adjacent
receipts and tables. The upstream Make build and final integration remain
the responsibility of the separately authorized assembly workflow.
