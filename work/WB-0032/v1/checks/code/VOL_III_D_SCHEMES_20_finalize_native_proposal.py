#!/usr/bin/env python3
"""Seal Paper XX's owned native proposal without editing any central file.

The twelve mathematical TeX bodies are inputs, checked against the root's
accepted hashes.  This program writes metadata only, then makes every owned
proposal file read-only.  It does not execute an upstream build or create new
mathematical check events: its eight prior-main rows materialize already
sealed checks, and its twelve native checks are the root's existing events.
"""

from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import io
import json
import os
import re


ROOT = Path(__file__).resolve().parents[2]
DEL = ROOT / "deliverables"
STAGE = DEL / "records/quotient_blind/PAPER20_NATIVE"
PREFIX = "VOL_III_D_SCHEMES_20_"
ACTOR = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed; /root/quotient_blind"
NOW = datetime.now(timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path):
    return json.loads(path.read_text())


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def split_values(value):
    return [x.strip() for x in value.split(";") if x.strip()]


def tsv_text(rows, fields):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


assert not (STAGE / (PREFIX + "native_seal.json")).exists(), "Already sealed: do not rerun"
root_read_path = DEL / "checks/records/paper20_root/VOL_III_D_SCHEMES_20_native_root_read.json"
root_events_path = DEL / "checks/records/paper20_root/VOL_III_D_SCHEMES_20_native_root_events.tsv"
addendum_path = DEL / "checks/records/sa23_audit/PAPER20/VOL_III_D_SCHEMES_PAPER20_rigidity_metadata_addendum.json"
successor_path = DEL / "checks/records/paper20_root/VOL_III_D_SCHEMES_20_mapping_root_successor.json"
expected_inputs = {
    root_read_path: "91da54abc53d8278991bea65bd4cb087c3152358278494d9d1f7a1e1f6a95641",
    root_events_path: "1e895661ff45ccf446c2aaa4e8cce0e7be7ae674a1e1c542ebed7aaa204350f2",
    addendum_path: "a220437d89e9e24bce805039f5d258f6a54656a3afdfbf341e6c9b7a6f0051e7",
    successor_path: "b2763ab6178abdc914c862fe3ae87f6663e1c94c001b169abf0ff96104c811d3",
}
for path, expected in expected_inputs.items():
    assert sha(path) == expected, path
    if path != addendum_path:
        assert path.stat().st_mode & 0o777 == 0o444, path

prior_specs = {
    "quotient_blind_original_reconstruction.md": "c6ee5429c6ece47d1dff6a7abe55ab166ebcb85d81614de5f4cc482b7f3efd50",
    "quotient_blind_exposure_log.md": "59eb01318c9f53476df24cc700f8b465d7ea259e5e866e9d695d3863428b01b8",
    "quotient_blind_input_hashes.sha256": "3c45e82a96f004894244f5947348545b5e89470fbaf60ea293ef1c56dac06586",
    "quotient_blind_seal_manifest.md": "8e88617e165108643cd7e1c5eedac34a818966f34d9b8f49ebc8cf31556a2acb",
    "quotient_blind_later_comparison.md": "4236004610ddfd2c1c0faee347dc592f89ec12d78f29eb3bf0fd459389f3692b",
    "quotient_blind_later_exposure_log.md": "74fd949579fe1a77a904e602329fc055716a1323d827b261c162b4f2d80e3924",
    "quotient_blind_v1_v2_exact.diff": "f61d68afb326a3aa33e73fa5a4a8bb5589d70e3d10ec9d6667039185c0cfac76",
    "quotient_blind_later_comparison_receipt.json": "12dbe12611ff103dd98557a085f1bff510229fd50e68bc4bfdbac653e22c14a5",
    "quotient_blind_later_seal_manifest.md": "58d9f6faecabc75c21fd32d0942b017b9bb0139e55ebf253ea5887bb1dde3c4e",
}
prior = []
for suffix, expected in prior_specs.items():
    path = STAGE.parent / (PREFIX + suffix)
    assert sha(path) == expected, path
    assert path.stat().st_mode & 0o777 == 0o444, path
    prior.append({"path": str(path.relative_to(DEL)), "sha256": expected, "mode": "0444"})

mapping_path = STAGE / (PREFIX + "native_mapping.tsv")
with mapping_path.open(newline="") as f:
    mapping_reader = csv.DictReader(f, delimiter="\t")
    mapping_fields = list(mapping_reader.fieldnames)
    mapping = list(mapping_reader)
assert len(mapping) == 12
root_read = load_json(root_read_path)
accepted = {x["native_label"]: x for x in root_read["units"]}
assert len(accepted) == 12
with root_events_path.open(newline="") as f:
    root_events = list(csv.DictReader(f, delimiter="\t"))
event_by_id = {x["event_id"]: x for x in root_events}
assert len(event_by_id) == 12
for row in mapping:
    path = Path(row["effective_staged_path"])
    acceptance = accepted[row["native_label"]]
    assert path == STAGE / row["unit_file"]
    assert sha(path) == row["unit_sha256"] == acceptance["sha256"], path
    assert row["kind"] in ("theorem", "proposition", "lemma", "example")
    assert not row["same_as"]
    assert event_by_id[acceptance["event_id"]]["statement_id"] == row["eid"]
    assert not path.is_symlink()

# Only presentation metadata changes from this point.  No TeX write occurs.
rigidity = next(r for r in mapping if r["native_label"] == "theorem-rigid-descent")
rigidity["text_transfer"] = (
    "Retains arbitrary-site universal rigidity, terminal marked descent groupoid "
    "and descended automorphism sheaf. The finite-Galois Aut_L=1 supplement "
    "uses a hypothesis weaker than universal automorphism-sheaf triviality; "
    "no comparison with geometric-field-only data for arbitrary fppf stacks "
    "and no least-field claim are asserted."
)
mapping_path.write_text(tsv_text(mapping, mapping_fields))
mapping_json_path = STAGE / (PREFIX + "native_mapping.json")
write_json(mapping_json_path, mapping)
order_path = STAGE / (PREFIX + "native_order.txt")
order_path.write_text("\n".join(r["native_label"] for r in mapping) + "\n")
unit_paths_path = STAGE / (PREFIX + "native_unit_paths.txt")
unit_paths_path.write_text("\n".join(r["unit_file"] for r in mapping) + "\n")

homes = sorted({r["extends_chapter"] for r in mapping})
assert homes == ["bootstrap", "criteria", "examples-stacks", "groupoids", "moduli", "stacks"]
for home in homes:
    path = STAGE / f"stacks_units/{home}/{home}.bib"
    if home != "moduli":
        assert not path.exists()
        path.write_text("% Empty proposed append input; preserve every existing canonical bibliography.\n")

# Materialize the eight historical main-check rows, never new work counts.
original_record = "records/quotient_blind/" + PREFIX + "quotient_blind_original_reconstruction.md"
original_exposure = "records/quotient_blind/" + PREFIX + "quotient_blind_exposure_log.md"
later_record = "records/quotient_blind/" + PREFIX + "quotient_blind_later_comparison.md"
later_exposure = "records/quotient_blind/" + PREFIX + "quotient_blind_later_exposure_log.md"
main_labels = {
    "A": "theorem-homogeneous-flatness",
    "B": "theorem-rigid-descent",
    "C": "theorem-hopf-torsors",
    "D": "theorem-alpha-p-groupoid",
}
main_scopes = {
    "A": "homogeneous quotient iff flat, both structure-group functors and arrows, independent finite nonflat subgroup counterexample",
    "B": "arbitrary-site universal-sheaf rigidity and terminal marked descent groupoid, plus the distinct finite-Galois Aut_L=1 supplement",
    "C": "finite locally free Hopf torsor groupoid, unital algebra coaction, faithful flatness, all arrows, ranks, invariants, base change and gluing",
    "D": "complete affine alpha_p torsor groupoid, essential surjectivity, every translation arrow and its direction, automorphisms and perfect-field polynomial quotient",
}
event_fields = ["event_id", "statement_id", "date", "who", "type", "scope", "outcome", "record_at"]
historical_events = []
for main, label in main_labels.items():
    historical_events.append({
        "event_id": f"CE-VOL-III-D-20-blind-{main}",
        "statement_id": "E:VOL_III_D_SCHEMES:" + label,
        "date": "2026-11-30",
        "who": ACTOR,
        "type": "independent-re-proof",
        "scope": (
            f"Original statement-only reconstruction of main {main}: {main_scopes[main]}. "
            "Only the exact statement packet, two statement-only supplements and their "
            "explicitly granted standard background were exposed. Same-model worker; "
            "no source/target proof, other worker output or external target proof was read. "
            "Closure 2026-11-30T09:11:06.078601+00:00; seal verified at "
            "09:11:06.079396 UTC, before first target exposure 09:18:24.243016 UTC. "
            "B supplements and supporting edge tests are included, never extra main events."
        ),
        "outcome": (
            "Reconstructed under the exact granted background; no main statement refuted. "
            + ("The unital algebra-map meaning of coaction is made explicit; linear-only weakening is refuted. " if main == "C" else "")
            + "This row materializes the already sealed check; it is not a new check performed during export."
        ),
        "record_at": original_record + " ; " + original_exposure,
    })
for main, label in main_labels.items():
    historical_events.append({
        "event_id": f"CE-VOL-III-D-20-later-{main}",
        "statement_id": "E:VOL_III_D_SCHEMES:" + label,
        "date": "2026-11-30",
        "who": ACTOR,
        "type": "targeted-proof-check",
        "scope": (
            f"Later source-aware comparison of main {main}: {main_scopes[main]}. "
            "After the original seal and root authorization, read complete frozen V1 "
            "TeX and all eleven V1 PDF pages, source geometry_K clauses Ka 15-45, "
            "Kc 126-166, Kd 170-190, Kf 284-317, Kg 320-387, then the complete V1-to-V2 "
            "diff, all final main statements and V2 PDF pages 1-4. Eleven proof environments "
            "were byte-identical. First target exposure 09:18:24.243016 UTC; first "
            "source exposure 09:18:24.245986 UTC; closure 09:28:51.009291 UTC. "
            "No external reference page was read during this comparison."
        ),
        "outcome": (
            "Accepted frozen V2; no unresolved main-proof gap. The relative-affineness "
            "correction and explicit unital algebra-map wording are present. This is "
            "one of exactly four recorded later main comparisons, not an independent "
            "reproof or a new export-stage check."
        ),
        "record_at": later_record + " ; " + later_exposure,
    })
prior_events_path = STAGE / (PREFIX + "prior_main_check_events.tsv")
prior_events_path.write_text(tsv_text(historical_events, event_fields))
prior_event_receipt_path = STAGE / (PREFIX + "prior_main_check_events_receipt.json")
write_json(prior_event_receipt_path, {
    "materialized_at_utc": NOW,
    "actor": ACTOR,
    "purpose": "Exact importer rows for already completed sealed work; no new mathematical events",
    "actual_original_main_checks": 4,
    "actual_later_main_comparisons": 4,
    "new_checks_created_by_materialization": 0,
    "event_table": str(prior_events_path.relative_to(DEL)),
    "event_table_sha256": sha(prior_events_path),
    "statement_packet_sha256": "ba2e6adf71aa96b7f8b47cbc0e11c4659bfecc5fdea7365fa9e46875d6ef2e3e",
    "statement_supplement_hashes": [
        "9885c233cc9435066dea360ac3ecae9483df21a9fe816b585d7b9288f56e81ca",
        "537f732f3deab60d760228f2884514e689f4bf94d3b6f897b6270c27757da5c1",
    ],
    "original_closed_utc": "2026-11-30T09:11:06.078601+00:00",
    "original_seal_verified_utc": "2026-11-30T09:11:06.079396+00:00",
    "later_closed_utc": "2026-11-30T09:28:51.009291+00:00",
    "first_target_exposure_utc": "2026-11-30T09:18:24.243016+00:00",
    "first_source_exposure_utc": "2026-11-30T09:18:24.245986+00:00",
    "prior_artifacts_verified_unchanged": prior,
    "all_B_supplements_in_one_main_B_event_per_phase": True,
    "native_adaptation_events": "Only the twelve existing root events, separately bound in native RECORDS",
})

# Candidate records use actual native proof inputs, not merely related tags.
outline_path = DEL / "checks/records/sa23_audit/PAPER20/VOL_III_D_SCHEMES_PAPER20_unit_outline_v2.tsv"
with outline_path.open(newline="") as f:
    outline = {r["native_label"]: r for r in csv.DictReader(f, delimiter="\t")}
addendum = load_json(addendum_path)
credit_override = addendum["unit_field_overrides"]["credit"]["new"]
paper_sha = "036f547c6999486b037f7ef2b66e8c559e5da9689d7ffff37d8e903e14637ddd"
paper_bib_sha = "b7af4c7a85379ca56ffe26cb9682db5386c98992e81641d46abc700ab19cffac"
records = []
for row in mapping:
    label = row["native_label"]
    src = outline[label]
    checks = []
    for main, main_label in main_labels.items():
        if label == main_label:
            checks.extend([f"CE-VOL-III-D-20-blind-{main}", f"CE-VOL-III-D-20-later-{main}"])
    checks.append(accepted[label]["event_id"])
    uses = split_values(row["native_dependencies"]) + split_values(row["stacks_dependencies"]) + split_values(row["outside_citations"])
    credit = credit_override if label == "theorem-rigid-descent" else src["credit"]
    provenance = {
        "result": "Current exposition with exact known-source credit; no priority claim",
        "unit_writer": ACTOR + "; later source-aware native adaptation",
        "source_identity": split_values(row["consolidated_ids"]),
        "clause_coverage": {"complete_statement_and_proof_transfer": row["text_transfer"]},
        "source_sha256": paper_sha,
        "bibliography_sha256": paper_bib_sha,
        "unit_sha256": row["unit_sha256"],
        "original_unit_sha256": row["unit_sha256"],
        "native_successor_changed": False,
        "native_read_receipt": str((STAGE / (PREFIX + "native_read_receipt.json")).relative_to(DEL)),
        "root_native_acceptance": str(root_read_path.relative_to(DEL)),
        "root_native_acceptance_sha256": sha(root_read_path),
        "root_native_event": accepted[label]["event_id"],
        "historical_source_outline": str(outline_path.relative_to(DEL)),
        "historical_source_outline_sha256": sha(outline_path),
    }
    if label == "theorem-rigid-descent":
        provenance["metadata_credit_successor"] = {
            "addendum": str(addendum_path.relative_to(DEL)),
            "addendum_sha256": sha(addendum_path),
            "root_acceptance": str(successor_path.relative_to(DEL)),
            "root_acceptance_sha256": sha(successor_path),
            "historical_V2_preserved": True,
            "mathematical_native_bytes_changed": False,
        }
    records.append({
        "label": label,
        "paper_label": row["paper_label"],
        "kind": row["kind"],
        "renders": row["eid"],
        "index_eid": split_values(row["consolidated_ids"]),
        "same_as": "",
        "credit": credit,
        "provenance": provenance,
        "uses": uses,
        "checks": checks,
        "status": "checked",
        "licence": "CC0-1.0",
        "extends_chapter": row["extends_chapter"],
        "unit_file": row["unit_file"],
        "stage_status": "proposed, mathematical bytes root-accepted; integration and upstream build separate",
        "stacks_relation": row["stacks_relation"],
    })
records_path = STAGE / (PREFIX + "RECORDS.proposed.jsonl")
records_path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records))

read_receipt_path = STAGE / (PREFIX + "native_read_receipt.json")
read_receipt = load_json(read_receipt_path)
for path in expected_inputs:
    read_receipt["reads"].append({
        "path": str(path),
        "sha256": sha(path),
        "read_scope": (
            "Complete root acceptance or exact bounded metadata addendum read before final binding; "
            "native event table also read in full compact event/statement/date/type form. "
            "One combined display truncated at the event-table boundary; the bounded "
            "credit addendum and complete compact event bindings were reread without truncation."
        ),
    })
read_receipt.update({
    "updated_utc": NOW,
    "root_native_check_events_bound": [r["event_id"] for r in root_events],
    "root_native_read_receipt": str(root_read_path.relative_to(DEL)),
    "root_native_read_receipt_sha256": sha(root_read_path),
    "root_native_event_table_sha256": sha(root_events_path),
    "metadata_only_rigidity_credit_addendum_applied": True,
    "rigidity_credit_exact_new_string": credit_override,
    "prior_sealed_artifacts_reverified": prior,
    "writer_native_check_events_created": 0,
    "upstream_build_executed": False,
    "all_twelve_mathematical_units_root_accepted_hashes_match": True,
})
write_json(read_receipt_path, read_receipt)

validation_path = STAGE / (PREFIX + "native_validation_receipt.json")
validation = load_json(validation_path)
validation.update({
    "recorded_utc": NOW,
    "read_receipt_pending_root_check_ids": False,
    "root_native_read_receipt_sha256": sha(root_read_path),
    "root_native_event_table_sha256": sha(root_events_path),
    "twelve_root_native_hashes_reverified": True,
    "historical_main_event_rows": 8,
    "new_main_events_from_materialization": 0,
    "new_native_writer_events": 0,
    "plain_label_order": order_path.name,
    "canonical_path_order": unit_paths_path.name,
    "mapping_json_is_exact_TSV_rows": True,
    "empty_bibliography_inputs": [h for h in homes if h != "moduli"],
    "canonical_bibliographies_replaced": False,
})
for item in validation["units"]:
    item["root_native_check_event"] = accepted[item["native_label"]]["event_id"]
write_json(validation_path, validation)

readme_path = STAGE / (PREFIX + "native_transfer_readme.md")
readme_path.write_text(f"""# Paper XX native proposal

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

`{PREFIX}native_mapping.json` is a JSON list identical to the TSV row
dictionaries. `effective_staged_path` is absolute; `unit_file` is canonical
relative to deliverables. `{PREFIX}native_order.txt` contains twelve plain
labels in an order that puts every local dependency first. The separate
`{PREFIX}native_unit_paths.txt` supplies the corresponding canonical paths.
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
""")

# Final consistency checks are about metadata and byte preservation only.
assert load_json(mapping_json_path) == list(csv.DictReader(mapping_path.open(), delimiter="\t"))
positions = {r["native_label"]: i for i, r in enumerate(mapping)}
assert len(positions) == 12
for row in mapping:
    for dep in split_values(row["native_dependencies"]):
        assert positions[dep] < positions[row["native_label"]]
    path = Path(row["effective_staged_path"])
    assert sha(path) == accepted[row["native_label"]]["sha256"]
    text = path.read_text()
    assert re.findall(r"\\label\{([^}]+)\}", text) == [row["native_label"]]
for record in records:
    assert record["checks"][-1] == accepted[record["label"]]["event_id"]
assert next(r for r in records if r["label"] == "theorem-rigid-descent")["credit"] == credit_override
assert len(list((STAGE / "stacks_units").glob("*/*.tex"))) == 12
assert len(list((STAGE / "stacks_units").glob("*/*.bib"))) == 6

payload_files = sorted(p for p in STAGE.rglob("*") if p.is_file())
assert all(not p.is_symlink() for p in payload_files)
assert not any(p.suffix in (".pdf", ".png", ".jpg") for p in payload_files)
sums_path = STAGE / (PREFIX + "native_SHA256SUMS.txt")
sums_path.write_text("".join(sha(p) + "  " + str(p.relative_to(STAGE)) + "\n" for p in payload_files))
payload_files.append(sums_path)
for path in payload_files:
    os.chmod(path, 0o444)
seal = {
    "sealed_utc": datetime.now(timezone.utc).isoformat(),
    "actor": ACTOR,
    "scope": "Twelve root-accepted native units and their metadata; no upstream build or central integration",
    "stage_root": str(STAGE),
    "native_unit_count": 12,
    "all_native_math_bytes_match_root_acceptance": True,
    "all_same_as_blank": True,
    "root_acceptance": {"path": str(root_read_path.relative_to(DEL)), "sha256": sha(root_read_path)},
    "root_events": {"path": str(root_events_path.relative_to(DEL)), "sha256": sha(root_events_path), "count": 12},
    "native_writer_proof_events_added": 0,
    "historical_original_main_checks": 4,
    "historical_later_main_comparisons": 4,
    "new_mathematical_checks_from_historical_row_materialization": 0,
    "mathematical_native_bytes_modified_after_root_acceptance": False,
    "central_files_modified": False,
    "upstream_build_executed": False,
    "empty_bibliographies_are_append_inputs_only": True,
    "metadata_preparation_program": {"path": str(Path(__file__).resolve().relative_to(DEL)), "sha256": sha(Path(__file__))},
    "prior_seals_preserved": prior,
    "metadata_input_bindings": [{"path": str(p.relative_to(DEL)), "sha256": sha(p), "observed_mode": format(p.stat().st_mode & 0o777, "04o")} for p in expected_inputs],
    "files": [{"path": str(p.relative_to(STAGE)), "sha256": sha(p), "bytes": p.stat().st_size, "mode": "0444"} for p in sorted(payload_files)],
    "self_hash_policy": "This JSON excludes its own hash; report its independently computed SHA-256 externally",
}
seal_path = STAGE / (PREFIX + "native_seal.json")
write_json(seal_path, seal)
os.chmod(seal_path, 0o444)
os.chmod(Path(__file__), 0o444)
for item in seal["files"]:
    path = STAGE / item["path"]
    assert sha(path) == item["sha256"]
    assert path.stat().st_mode & 0o777 == 0o444
for suffix, expected in prior_specs.items():
    path = STAGE.parent / (PREFIX + suffix)
    assert sha(path) == expected
    assert path.stat().st_mode & 0o777 == 0o444
print(json.dumps({
    "sealed_at_utc": seal["sealed_utc"],
    "native_units": 12,
    "payload_files": len(seal["files"]),
    "seal_path": str(seal_path),
    "seal_sha256": sha(seal_path),
    "outputs": [{"path": str(p.relative_to(DEL)), "sha256": sha(p)} for p in [mapping_path, mapping_json_path, order_path, unit_paths_path, read_receipt_path, validation_path, records_path, prior_events_path, prior_event_receipt_path, sums_path, STAGE / "checks/stacks_units/moduli/moduli.bib"]],
}, ensure_ascii=False, indent=2))
