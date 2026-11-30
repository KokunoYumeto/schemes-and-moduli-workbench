# Independent integrity receipt — eight core routing cohorts

**Result: PASS at 2026-11-30T05:46:59.702700+00:00.** All requested fixed and current cumulative hashes match; the route counts, protected prior tables, cache identities, and freshly re-extracted physical objects agree. This is a routing-integrity result, not mathematical certification. The central overlay remains root's separate responsibility.

## Scope and counts

All eight completion receipts were read in full. Each cohort has exactly eight fixed artifacts: routes, scope, status, source evidence, source-verification report, handoff, summary-refresh record, and cohort routing code.

| Cohort | New routes | Fixed artifact hashes | Fresh physical-object matches |
|---|---:|---:|---:|
| cote161_5 | 75 | 8/8 | 75/75 |
| cote161_2 | 73 | 8/8 | 73/73 |
| cote161_6 | 58 | 8/8 | 58/58 |
| cote93 | 34 | 8/8 | 34/34 |
| cote123 | 11 | 8/8 | 11/11 |
| cote161_1 | 10 | 8/8 | 10/10 |
| cote162_1 | 9 | 8/8 | 9/9 |
| core_residual | 7 | 8/8 | 7/7 |
| **Total** | **277** | **64/64** | **277/277** |

The new routes are **34 claims, 150 items, and 93 problems**, all distinct by canonical ID and EID. They add to the preceding 4,298 identities without overlap. Independent reading of all **44 route tables** yields **4,575 distinct core identities: 2,026 claims, 1,844 items, and 705 problems**. Every one of those 4,575 route object hashes matches the canonical cache. The 908 separate apparatus identities are excluded, and the cache has no unrouted claim/item/problem object.

The latest refresh's 43 prior-table records agree exactly, including hashes and row counts, with the preceding cote162_1 refresh. All 43 current files match those protected hashes and contain 4,568 distinct identities. Adding the seven core_residual rows gives 4,575. All 44 files also match the latest refresh's listed current hashes.

## Current cumulative boundary

Only the latest core_residual receipt was used for the two evolving artifacts. The fourteen earlier cumulative hash entries were intentionally treated as superseded, not as failures.

- Cumulative summary: `7eee6594e79f0dc1981715dc502982517fa8459b21eda3dce3326460ac71b198`.
- Umbrella routing code: `e11c02b4baed4c89f9520c42f3209af897db5c9aa158fbbc04b68abb31b82ece`.
- Latest refresh: `fd1d63da7832c02800f8f135c827852f972d5aa8b86fe7b06f281df1ac3fae38`.
- Previous 43-table refresh: `45998f8cb99d2d2fc26d957613183f7120da2626fd4319196a6ede42608aac01`.

The receipt sequence, per-cohort categories and volumes, verification-round sizes, completed/read/scope totals, and latest cumulative category/volume totals all reconcile.

## Per-object source verification

Every new route was joined to its scope row, evidence row, verification round, and cache object. Canonical ID, EID, object hash, historical locator, physical file, exact first/last lines, verification timestamp, inherited-check count, and evidence boundary agree. The verification rounds contain exactly the cohort IDs without omissions or duplicates.

A newly authored read-only range reader freshly extracted all 277 physical ledger blocks. It checked their header EIDs and terminal markers, parsed their complete JSON objects, and compared each object with the cache and route/evidence hash. It did not execute an inventory writer or reuse the existing parser as an execution dependency.

The physical carrier is `RESULTS_LEDGER_20261128/results/OTHER_other_sources_notes_papers_outside_results.tex`: **123,860,097 bytes**, freshly hashed as `bf8eea38870b9e758f1eb264e77607cf8a951f283067f1c7873cdb78646e0b8b`. Its size/hash match MANIFEST and every evidence report. MANIFEST itself matches `94bb2e411b47b1ee9a7ca4abcd7e305844a9e9aedd350ce23a9dc87160785dd6`. Each historical aggregate filename is explicitly in NOT_ATTACHED. No raw canonical source extracts were exported.

## Exact documentary overlay dispositions

All fourteen entries were read. Every one has category **`item`**, volume **`III.D`**, **`mathematical_claim_present=false`**, and the exact role **`documentary source apparatus; no theorem stated`**. Preserve the distinction between the proposed inventory state and the scope-record state:

| Code/cohort | Exact proposed inventory state | Exact scope-record state |
|---|---|---|
| W — cote162_1, nine items | `documentary source apparatus; witness-identification gates only` | `full documentary object read and routed; source/witness-identification gates only` |
| P — core_residual, five items | `documentary source apparatus; source/provenance-identification gates only` | `full documentary object read and routed; source/provenance-identification gates only` |

| Canonical ID | State code | Documentary boundary retained |
|---|---|---|
| D11-10047 | W | Loan-register cover; tentative page count is not established. |
| D11-10048 | W | Borrowers, cancellations, and an uncertain entry date; no return inference. |
| D11-10049 | W | Title/number fragments and cancelled Quillen link; glyphs remain unresolved. |
| D11-10050 | W | Katz continuation conflicts between textual witnesses; no fresh image decision. |
| D11-10051 | W | Citation year, listed letter date, and live/cancelled headings stay distinct. |
| D11-10052 | W | Cartier/Cartan and collaborator ambiguities remain unresolved. |
| D11-10053 | W | Administrative reminders are not research problems; title attachments remain bounded. |
| D11-10054 | W | Motif abbreviation and borrower brace boundary; no unseen theorem inferred. |
| D11-10055 | W | Citation year and competing title glyphs; no source-status promotion. |
| SA13-1 | P | Earlier project register with preserved merged occurrences; no current theorem. |
| SA13-475 | P | RETURNED statuses are not referee judgments or mathematical verdicts. |
| SA13-476 | P | Old hash/image/QA reports are provenance, not re-performed audits. |
| SA23-80 | P | Title leaves, foliation, scan counts, and catalogue pages are distinct measures. |
| SA23-92 | P | Unprovided appendices and an inventory-note pointer, not a manuscript locus. |

These records receive source/witness or provenance-identification gates only, **no mathematical proof gate**. The other two core_residual records are excluded from this documentary treatment: **D11-10035** and **MP-D11-015** explicitly have `mathematical_claim_present=true`, role `full-content routing and scoped comparison`, and proposed state `substantively routed; proof and literature gates remain`. This receipt does not alter other protected roles or promote any proof status.

## No-write and no-promotion boundary

All eight completion receipts/statuses, the latest refresh, and the cumulative summary consistently record zero new proof events/checks, zero new mathematical-same relations, zero historical-check promotions, and no central writes/application. This verifier executed no cohort publisher, umbrella writer, or overlay command and wrote only its owned scratch files and these new verification artifacts. The paper XVIII original and both immutable proof audits were rehashed unchanged, as were all entries in the original checksum manifest.

## Actual limitations

- This is a read-only routing integrity and documentary-role review, not new mathematical proof or publication certification.
- All 277 physical canonical objects were freshly extracted and compared mechanically; their source proofs were not independently re-proved or all semantically reviewed in this task.
- Historical aggregate JSONs remain recorded as NOT_ATTACHED; fidelity is to the attached physical ledger and its cached canonical objects, not to unseen archives, images, old QA files, or publications.
- Writer or publisher scripts and central overlay code were not executed. Historical no-central-write/no-promotion claims were checked for consistency across receipts, statuses, refresh, and summary; no independent filesystem history was available to attest all past writes.
- Two-run umbrella idempotence is a recorded prior check, not re-executed here because the assigned task forbids modifying inventory outputs.
- Acceptance is bound to the latest core_residual receipt and the hashes recorded here; older cumulative hashes are intentionally superseded.
- The eight handoff files were hash-verified; root owns their complete substantive reading and the central overlay implementation review.
- The 908 separate apparatus identities remain outside the completed core-reading milestone.
- The paper XVIII sealed original and both immutable proof audits were rehashed unchanged; this new integrity task does not retroactively change their exposure boundaries.

The companion detail JSON records every fixed/current artifact hash, all 44 table hashes, all fourteen exact documentary rows, the cohort receipt digests, and the fresh-check results. The accompanying read-only checker records the executed assertions. This compact receipt and its companions were created exclusively and made 0444 at 2026-11-30T05:49:15.290039+00:00.
