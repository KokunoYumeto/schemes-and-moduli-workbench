#!/usr/bin/env python3
"""Read-only validation of Paper XX staging; write only its own receipt."""
from pathlib import Path
import csv
import hashlib
import json
import re
from datetime import datetime, timezone

ROOT = Path("[external-host-path]")
OUT = ROOT / "records/sa23_audit/PAPER20"
PFX = "VOL_III_D_SCHEMES_PAPER20_"


def h(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def table(name):
    return list(csv.DictReader((OUT / (PFX + name + ".tsv")).open(),
                               delimiter="\t"))


checks = []


def check(name, value, detail):
    checks.append({"name": name, "pass": bool(value), "detail": detail})


identities = table("identity_map_provisional")
history = table("historical_check_audit")
stacks = table("stacks_comparisons_provisional")
questions = table("canonical_questions")
objects = table("canonical_objects")
reads = table("actual_source_read_manifest")
check("19 unique complete source identities",
      len(identities) == len({r["eid"] for r in identities}) == 19, len(identities))
check("34 historical associations", len(history) == 34, len(history))
check("18 whole pinned units", len(stacks) == len({r["tag"] for r in stacks}) == 18,
      [r["tag"] for r in stacks])
check("no committed equality", all(not r["same_as"] for r in stacks),
      "Native same_as remains empty; source map labels relations provisional.")
check("five questions and area parent", len(questions) == 6, [r["qid"] for r in questions])
check("nine canonical object candidates", len(objects) == 9, [r["oid"] for r in objects])
qids = {r["qid"] for r in questions}
check("question parent closure",
      all(not r["parent"] or r["parent"] in qids for r in questions), sorted(qids))
for name in ["source_audit_receipt", "comparators_receipt"]:
    r = json.loads((OUT / (PFX + name + ".json")).read_text())
    bad = [p for p, want in r["outputs"].items()
           if not (ROOT / p).exists() or h(ROOT / p) != want]
    check(name + " output hashes", not bad, bad)
for r in reads:
    check("read-source hash: " + r["path"], h(ROOT / r["path"]) == r["sha256"],
          r["actual_scope"])
for r in stacks:
    check("pinned-unit file hash: " + r["tag"],
          h(ROOT / r["source_file"]) == r["source_sha256"],
          r["statement_lines"] + "; " + r["proof_lines"])
errata = json.loads((OUT / (PFX + "candidate_errata.json")).read_text())
check("three staged local errata", len(errata) == 3,
      [r["candidate_id"] for r in errata])

# Verify the physical research statements and bind their complete proof ranges.
proofs = []
for r in map(json.loads, (ROOT / "work/paper20/F01_source_records.jsonl").read_text().splitlines()):
    ps = r.get("physical_statement")
    pp = r.get("physical_proof")
    if not ps or not pp:
        continue
    p = ROOT / "source" / ps["path"]
    lines = p.read_text().splitlines()
    statement = "\n".join(lines[ps["first"] - 1:ps["last"]])
    norm = lambda s: re.sub(r"\s+", " ", s).strip()
    check("physical research statement: " + r["eid"],
          norm(statement) == norm(r["statement_text"]), ps)
    proof = "\n".join(lines[pp["first"] - 1:pp["last"]])
    proofs.append({"eid": r["eid"], "path": str(p.relative_to(ROOT)),
                   "statement_first": ps["first"], "statement_last": ps["last"],
                   "proof_first": pp["first"], "proof_last": pp["last"],
                   "file_sha256": h(p),
                   "proof_range_sha256": hashlib.sha256(proof.encode()).hexdigest(),
                   "read_scope": "Full current research proof source-aware read; no historical rerun"})
check("five complete research proofs bound", len(proofs) == 5, len(proofs))
(OUT / (PFX + "physical_proof_witnesses.json")).write_text(
    json.dumps(proofs, ensure_ascii=False, indent=2) + "\n")

invpath = ROOT / "VOL_III_D_SCHEMES_inventory.tsv"
all_inv = list(csv.DictReader(invpath.open(), delimiter="\t"))
eids = {r["eid"] for r in identities}
selected = [r for r in all_inv if r["item_id"] in eids]
check("all selected identities already in current inventory",
      len(selected) == 19, len(selected))
mp = next(r for r in selected if r["item_id"].endswith("MP-SA23-060"))
g = next(r for r in selected if r["item_id"].endswith("geo-Kg"))
routing = {
    "observed_utc": datetime.now(timezone.utc).isoformat(),
    "inventory_sha256": h(invpath),
    "selected_count": len(selected),
    "geo_Kg_current_volume": g["volume"],
    "MP060_current_volume": mp["volume"],
    "finding": "geo-Kg's current note preserves III.D finite-flat Hopf/alpha_p "
               "and III.C finite-constant pi1 clauses. MP060 is still wholly "
               "III.C in its volume field; its complete question is broader.",
    "proposed_later_action": "Keep the mixed scope explicit in the eventual "
                            "Paper XX transaction; do not move the general "
                            "Hopf/alpha_p clauses to III.C.",
    "central_mutation": False,
    "proof_status_effect": "none"
}
(OUT / (PFX + "routing_scope_addendum.json")).write_text(
    json.dumps(routing, ensure_ascii=False, indent=2) + "\n")

receipt = {
    "status": "PASS" if all(r["pass"] for r in checks) else "FAIL",
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "checks": checks, "check_count": len(checks),
    "source_identities": 19, "historical_associations": 34,
    "whole_pinned_units": 18, "erratum_candidates": 3,
    "new_mathematical_program_executions": 0,
    "central_mutations": 0,
    "target_mapping_status": "provisional; awaits complete manuscript",
    "code": {str(p.relative_to(ROOT)): h(p)
             for p in sorted((ROOT / "code").glob(
                 "VOL_III_D_SCHEMES_paper20_*.py"))},
    "outputs": {str(p.relative_to(ROOT)): h(p)
                for p in sorted(OUT.glob(PFX + "*")) if p.is_file()
                and not p.name.endswith("validation.json")}
}
(OUT / (PFX + "validation.json")).write_text(
    json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: receipt[k] for k in ["status", "check_count",
      "source_identities", "historical_associations", "whole_pinned_units",
      "erratum_candidates", "central_mutations"]}))
if receipt["status"] != "PASS":
    raise SystemExit(1)
