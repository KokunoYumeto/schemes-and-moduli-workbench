#!/usr/bin/env python3
"""Prepare only Paper XX's authored source audit; never mutate central tables."""
from pathlib import Path
import csv
import hashlib
import json
import re
from datetime import datetime, timezone

ROOT = Path("[external-host-path]")
OUT = ROOT / "records/sa23_audit/PAPER20"
OUT.mkdir(parents=True, exist_ok=True)
STAMP = datetime.now(timezone.utc).isoformat()
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode, /root/sa23_audit; effort not exposed"
RECS = [json.loads(x) for x in
        (ROOT / "work/paper20/F01_source_records.jsonl").read_text().splitlines()]
assert len(RECS) == 19 and len({r["eid"] for r in RECS}) == 19
PREFIX = "VOL_III_D_SCHEMES_PAPER20_"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_json(name, data):
    p = OUT / (PREFIX + name + ".json")
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    return p


def write_tsv(name, rows, fields=None):
    p = OUT / (PREFIX + name + ".tsv")
    if fields is None:
        fields = list(rows[0])
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=fields,
                           lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return p


def source_case(eid):
    return eid.rsplit(":", 1)[1]


# Every summary below was authored after reading the entire corresponding
# envelope, including its scope qualifiers, inherited checks and links.
SCOPES = {
 "geo-Ka": (
  "For a stack in a topology with effective descent, a covering U→S and an "
  "object whose automorphism sheaf is trivial after every base change, locally "
  "isomorphic two pullbacks give a unique effective descent compatible with "
  "the given object. A separate finite-Galois sentence uses the ambiguous "
  "phrase geometric automorphism group. The surrounding text excludes an "
  "automatic least ring/field of definition.",
  "Proposed main B covers the fppf specialization and explicitly proves "
  "triviality of the descended automorphism sheaf. The research statement "
  "allows a general chosen topology. Preserve the finite-Galois wording "
  "qualification separately.",
  "No whole-same decision before the manuscript. Full sheaf triviality is "
  "stronger than trivial geometric-point sets; α_p does not by itself refute "
  "finite-Galois descent, since the relevant tensor products are products "
  "of fields."),
 "geo-Kc": (
  "For a finitely presented closed subgroup G of GL_n over a scheme S, the "
  "fppf orbit sheaf GL_n/G is an algebraic space exactly when G/S is flat. "
  "The statement includes failure without flatness for a finite commutative "
  "subgroup of GL_2 over an Artinian base. The proof uses A=F_2[ε]/ε² "
  "and B=A[x]/(εx,x²), additive Hopf operations, and [H/G / H]≃BG.",
  "Proposed main A contains the complete iff and this example, and adds the "
  "torsor/faithfully-flat-locally-finitely-presented quotient-map conclusions.",
  "Whole source covered by the proposed packet, with additional conclusions; "
  "target equality remains uncommitted. This refutes a precise universal "
  "nonflat representability hope, not every possible nonflat quotient."),
 "geo-Kd": (
  "Known: a GL_n action on an algebraic space with trivial stabilizer "
  "functors has an algebraic-space fppf quotient and torsor quotient map. "
  "The proof's G_m action g·x=g²x has no common fixed point but stabilizer "
  "μ_2; it separates that phrase from freeness. Scheme representability "
  "needs additional hypotheses.",
  "A separately credited known free-action unit is needed; Stacks 06PH "
  "is more general, allowing any flat locally finitely presented group "
  "algebraic space.",
  "The g² example is not a counterexample to existence of an "
  "algebraic-space quotient. No assertion that the unsigned source's "
  "quoted phrase means scheme-theoretic freeness."),
 "geo-Kf": (
  "For an arbitrary affine G/Y, fppf principal G-bundles on X are classified "
  "up to isomorphism by H¹_fppf(X,G_X), a pointed set in general and an "
  "abelian group when G is commutative; the groupoid retains automorphisms. "
  "For X/Y proper flat finitely presented and G/Y affine flat finitely "
  "presented, Bun_G is algebraic, locally of finite presentation, and has "
  "affine diagonal. Proof: cocycles and affine descent; known "
  "Hall–Rydh Theorem 1.2 applied to Hom_Y(X,BG).",
  "Requires a separate classification/known relative-moduli unit beyond "
  "main C and D. Nonflat affine groups retain cover/cocycle classification.",
  "No algebraicity assertion for arbitrary nonflat G and no coarse-moduli "
  "existence assertion. The curve smoothness/dimension clause in C092 "
  "is not part of this research theorem."),
 "geo-Kg": (
  "Compound: finite constant G-torsors on a connected scheme are continuous "
  "π₁^et→G homomorphisms modulo conjugacy, with a chosen fibre point "
  "removing conjugacy. For finite locally free G=Spec B over Spec R, the "
  "complete torsor groupoid is finite locally free faithfully flat "
  "R-algebras C with counital coassociative B-coaction and canonical "
  "isomorphism C⊗C→C⊗B; algebra maps reverse geometric arrows. These data "
  "glue over affine covers. For every F_p-algebra R, H¹_fppf(α_p)=R/R^p. "
  "The proof additionally retains covering/cocycle classification for "
  "nonflat finite groups and gives the k[t] infinite family.",
  "Main C covers and strengthens the finite-flat groupoid clause; main D "
  "strengthens the α_p class formula to a complete explicit groupoid. "
  "Keep the finite-constant π₁ clause routed to III.C and the general "
  "Hopf/α_p clauses in III.D.",
  "No whole-same link to either main C or D. Faithful flatness cannot be "
  "replaced by the canonical-map isomorphism alone; nonflat torsors need "
  "not themselves be flat covers."),
 "C-SA23-ega-086": (
  "Bare archival question on rings of definition for structures without "
  "automorphisms, followed by the modern qualification: universal trivial "
  "automorphism sheaf gives uniqueness, while locally isomorphic pullbacks "
  "and effective descent are still needed for existence. The structure "
  "category and a candidate least ring are unspecified.",
  "Main B supplies an exact sufficient descent theorem only.",
  "Broad archival programme remains unclosed; not identical to geo-Ka."),
 "C-SA23-ega-089": (
  "Archival programme of quotients without flatness. Current correction "
  "singles out the GL_n/G iff and the finite nonflat dual-number example. "
  "The heading does not specify a quotient category or replacement "
  "hypotheses and does not assert a valid universal theorem.",
  "Main A refutes the specified universal representability reading and "
  "supplies the exact homogeneous-space repair.",
  "Not a whole equality with the broad programme; distinguish "
  "algebraic spaces, quotient stacks and categorical quotients."),
 "C-SA23-ega-090": (
  "Archival GL_n quotient request quotes sans point fixe and carries a "
  "Mumford annotation. Modern positive statement assumes trivial "
  "stabilizer functors, while absence of a common fixed point is weaker. "
  "Scheme quotient existence is separate.",
  "Known free-action unit and explicit g² distinction.",
  "Preserve the quotation and uncertain original intent. Its historical "
  "rests_on description incorrectly describes a finite-group invariant "
  "affine-neighbourhood theorem."),
 "C-SA23-ega-092": (
  "Compound relative principal-bundle programme for affine G/Y, separating "
  "commutative and possibly noncommutative groups. Modern clauses: "
  "H¹ classification with groupoid automorphisms; Hall–Rydh algebraicity "
  "and affine diagonal under proper-flat-finite-presentation source and "
  "affine-flat-finite-presentation group; and known smooth curve clause: "
  "C/S smooth projective of genus g, S locally Noetherian, G/S reductive "
  "implies Bun_G algebraic and smooth of relative dimension "
  "(g−1)dim G. Coarse moduli requires further stability/boundedness.",
  "Both general relative-moduli and separately credited curve units are "
  "needed for complete positive-clause coverage.",
  "Heinloth–Schmitt prints locally finite type; local finite presentation "
  "also follows from smoothness (Stacks 0DNP). No coarse-moduli or "
  "arbitrary nonflat algebraicity conclusion. Historical homogeneous-space "
  "link text does not describe geo-Kf."),
 "C-SA23-ega-093": (
  "Finite structural-group subcase, retaining the source's finite rather "
  "than finite étale scope. Modern clauses distinguish finite constant "
  "π₁ classification from arbitrary finite locally free Hopf-comodule "
  "torsors and the α_p quotient R/R^p; nonflat finite groups retain the "
  "cover/cocycle framework rather than a flat torsor-algebra assertion.",
  "Main C and D cover the III.D positive clauses; the π₁ clause remains "
  "separately credited and III.C-routed.",
  "No whole same to C or D; the old noncommutative-nilpotent-Hopf "
  "rests_on gloss is not the content of geo-Kg."),
 "SA23-1311": (
  "Item-level source heading: rings of definition for structures without "
  "automorphisms; linked claim C086. Category, candidate ring and "
  "effectivity assumptions are not supplied by the heading.",
  "Partial answer by main B.",
  "Item identity is preserved separately from claim C086 and geo-Ka."),
 "SA23-1314": (
  "Item-level source heading: passage to quotients without a flatness "
  "hypothesis; linked claim C089, without specifying quotient category.",
  "Precise counterexample and repair by main A.",
  "Not a theorem identity or a whole settlement of all nonflat quotients."),
 "SA23-1315": (
  "Item-level GL_n quotient heading with quoted sans point fixe and "
  "Mumford annotation, linked claim C090.",
  "Known free-action statement plus the g² distinction.",
  "Do not silently replace the archival phrase by freeness."),
 "SA23-1317": (
  "Compound item for principal affine-group bundles and the finite "
  "structural-group subcase, explicitly linked to both C092 and C093. "
  "It therefore retains relative classification, commutativity, curve "
  "moduli, mapping-stack, finite-flat, finite-étale and nonflat boundaries.",
  "Requires all corresponding ancillary known units and C/D clauses.",
  "No whole-same to one numbered theorem; coarse-moduli/programme "
  "questions and source-reading alternatives remain separate."),
 "MP-SA23-053": (
  "Question: rings of definition for structures without automorphisms "
  "at the breadth of the source; current qualified outcome is only "
  "uniqueness plus effective descent under specified hypotheses.",
  "Main B is a bounded answer.",
  "Do not mark its broad question settled."),
 "MP-SA23-056": (
  "Question: passage to quotients without flatness, with historical "
  "programme occurrence on scan003 and live heading on scan011. "
  "Current outcome is the GL_n/G iff and nonflat example.",
  "Main A is a bounded refutation/repair.",
  "Current scan003 nonflat quotient heading is line17; older coordinates "
  "must remain historical. No blanket denial of nonflat quotients."),
 "MP-SA23-057": (
  "Question: quotient by GL_n acting sans point fixe, with original "
  "ambiguity and Mumford annotation retained.",
  "Known free-action answer and a precise nonfree example.",
  "No whole question closure or historical interpretation promoted to fact."),
 "MP-SA23-059": (
  "Question: relative principal-bundle classification for affine structural "
  "group, commutative and possibly noncommutative cases, with the modern "
  "H¹/mapping-stack and curve/reductive Bun_G clauses in its context. "
  "Its historical parenthetical transcription and finite-case progress "
  "annotation differ from the current supplied scan011 TeX.",
  "All relevant known classification/moduli clauses plus C/D as special "
  "cases; exact final unit assignment awaits the manuscript.",
  "Preserve coarse-moduli and broad source programme, and both textual "
  "versions; no new ink or authorship adjudication."),
 "MP-SA23-060": (
  "Question: the finite structural-group case, retaining the uncertain "
  "progress annotation. Finite constant, finite locally free nonétale, "
  "and nonflat finite groups must be distinguished.",
  "C/D answer precise III.D clauses; π₁ remains III.C.",
  "No whole equality or declaration that finite means finite étale.")
}
assert set(SCOPES) == {source_case(r["eid"]) for r in RECS}

source_files = {}
rows = []
witnesses = []
history = []
for r in RECS:
    p = ROOT / "source" / r["ledger_file"]
    if p not in source_files:
        source_files[p] = (p.read_bytes(), p.read_text().splitlines())
    data, lines = source_files[p]
    lo, hi = r["ledger_first_line"], r["ledger_last_line"]
    block = "\n".join(lines[lo - 1:hi])
    assert r["eid"] in block
    assert re.sub(r"\s+", " ", r["statement_text"]).strip() in \
           re.sub(r"\s+", " ", block)
    k = source_case(r["eid"])
    scope, target, boundary = SCOPES[k]
    witnesses.append({
        "eid": r["eid"], "ledger_file": str(p.relative_to(ROOT)),
        "ledger_first_line": lo, "ledger_last_line": hi,
        "ledger_file_sha256": sha(data),
        "ledger_block_sha256": sha(block.encode()),
        "cached_statement_sha256": sha(r["statement_text"].encode()),
        "normalized_statement_contained": True,
        "actual_read_scope": "Whole cached envelope; physical block containment checked",
        "historical_check_rows": len(r["inherited_checks"]),
        "run_aliases": r["entry"].get("run_ids", "")
    })
    rows.append({
        "eid": r["eid"], "kind": r["kind"],
        "source_locator": f"{p.relative_to(ROOT)}:{lo}-{hi}",
        "original_statement_locator": r["entry"]["statement_at"],
        "complete_source_scope": scope,
        "provisional_packet_coverage": target,
        "identity_and_scope_boundary": boundary,
        "same_link_status": "none committed; compare final whole target first",
        "historical_check_rows": len(r["inherited_checks"]),
        "current_read_status": "whole source envelope read; no inherited proof credit"
    })
    for e in r["inherited_checks"]:
        history.append({
            "eid": r["eid"], "original_date": e["date"],
            "original_who": e["who"], "original_type": e["type"],
            "original_scope": e["scope"], "original_found": e["found"],
            "original_record_at": e["record_at"],
            "ledger_check_row": e.get("ledger_row", ""),
            "original_row_sha256": sha(json.dumps(
                e, ensure_ascii=False, sort_keys=True).encode()),
            "current_status": "read as historical metadata; not rerun or upgraded"
        })
assert len(history) == 34
write_tsv("identity_map_provisional", rows)
write_tsv("historical_check_audit", history)
write_json("source_witnesses", witnesses)

# Exact canonical question/object records are apparatus, not proof events.
qids = {"Q:area-algebraic-geometry"} | {
    "Q:dossier-ega-sga-mp-sa23-" + x for x in ["053", "056", "057", "059", "060"]}
oids = {"O:descent", "O:schemes", "O:group-schemes", "O:fundamental-groups",
        "O:torsors", "O:hopf-algebras", "O:hopf-comodules",
        "O:flat-cohomology", "O:sa20-algebraic-spaces-stacks"}
for table, ids, key in [("QUESTIONS", qids, "qid"), ("OBJECTS", oids, "oid")]:
    p = ROOT / "source/RESULTS_LEDGER_20261128/tables" / (table + ".tsv")
    with p.open() as f:
        rdr = csv.DictReader(f, delimiter="\t")
        fields = rdr.fieldnames
        selected = [r for r in rdr if r[key] in ids]
    assert {r[key] for r in selected} == ids
    write_tsv("canonical_" + table.lower(), selected, fields)

placements = []
eids = {r["eid"] for r in RECS}
for filename in ["PLACEMENT.tsv", "PLACEMENT_ROWS.tsv"]:
    p = ROOT / "source/stacks/placement" / filename
    with p.open() as f:
        rr = list(csv.DictReader(f, delimiter="\t"))
    hits = [r for r in rr if r.get("representative_eid", r.get("eid")) in eids]
    placements.append({
        "path": str(p.relative_to(ROOT)), "sha256": sha(p.read_bytes()),
        "searched_exact_eids": sorted(eids), "matching_rows": hits,
        "scope": "Exact selected identity search; not a claim of no related units"
    })
write_json("existing_placement_search", placements)

review = [
 "# Paper XX: provisional F01 source identity audit",
 "",
 f"Recorded {STAMP}. Reviewer: {WHO}.",
 "",
 "## Boundary",
 "",
 "All 19 selected envelopes were read in full, including their mathematical "
 "qualifications, provenance, inherited check rows and links. The five current "
 "research statements and proofs were also read in geometry_K.tex. No Paper XX "
 "manuscript or fresh reconstruction was read. This is a source-aware audit; "
 "it is not a blind reproof, a rerun of the old finite programs, or a publication "
 "gate. No central record, paper, or native unit is modified.",
 "",
 "The proposed statement-only packet is used only to identify future mapping "
 "needs. It does not authorize whole-statement equality links to evolving text.",
 "",
 "## Nineteen complete comparisons",
 ""
]
for row in rows:
    review += [
        "### " + row["eid"], "",
        "**Source scope.** " + row["complete_source_scope"], "",
        "**Provisional coverage.** " + row["provisional_packet_coverage"], "",
        "**Boundary.** " + row["identity_and_scope_boundary"], "",
        "Physical ledger witness: " + row["source_locator"] + ". "
        + str(row["historical_check_rows"]) + " historical check rows retained.", ""
    ]
review += [
 "## Source-version distinctions",
 "",
 "Current supplied source/his_text/26/26_scan011.tex was read completely, "
 "lines 1–56. Its item (f), lines 29–35, has the alternatives sur|en X/Y "
 "and pr|par exemple|courbes; its finite-case margin reads rédiger|vérifier. "
 "The current research introduction and older canonical problem cues instead "
 "report par modules|par un autre, and an older progress cue also includes "
 "vérifié. These are preserved as different textual versions. No original "
 "manuscript image was inspected by this reviewer, and no handwriting, date "
 "or alternative reading is newly adjudicated.",
 "",
 "The complete current scan003 (lines 1–52) was read: the nonflat quotient "
 "programme is now line 17, and the nonflat descent heading is line 13. "
 "Older combined-transcription coordinates in MP056 are historical. The "
 "existing cote26 review and selected readings/entry rows themselves warn "
 "that their coordinates and transcription version differ from supplied TeX.",
 "",
 "## Historical checks and incorrect link descriptions",
 "",
 "There are 34 selected normalized historical check rows: 18 attached to "
 "the five research identities and 16 to the fourteen dossier identities. "
 "Original selected research CHECK_EVENTS and intake rows were read in full. "
 "Their longer outcomes explain where the normalized ledger truncates a "
 "sentence. The original dossier shard has one shared finite-program event "
 "at CHECK_EVENTS.tsv:176, covering C089/C093/C096; the normalized ledger "
 "projects it into separate selected rows for C089 and C093, with different "
 "aggregate locators 176 and 177. Those are two indexed associations, not "
 "two newly observed executions. Historical shared scope and both original "
 "locators must survive any later importer.",
 "",
 "The source historical links C090→geo-Kd, C092→geo-Kf and C093→geo-Kg "
 "respectively describe finite-group invariant-neighbourhood quotients, "
 "homogeneous-space quotients, and noncommutative nilpotent groups. Those "
 "descriptions do not match the linked complete statements. They are "
 "retained as historical text; they supply no current proof dependency. "
 "Our actual scope map above uses GL_n freeness, H¹/mapping-stack "
 "classification, and finite-flat Hopf/α_p classification respectively.",
 "",
 "## Question and object gates",
 "",
 "Five canonical problem questions and the algebraic-geometry area parent "
 "were read and saved as exact apparatus rows. None is proposed settled "
 "wholesale. Reusable subject objects are descent, schemes, group schemes, "
 "torsors, Hopf algebras/comodules, flat cohomology and algebraic spaces/stacks. "
 "The fundamental-group object belongs only to the finite-constant clause. "
 "The area's crystalline-cohomology object is reference-closure apparatus, "
 "not a proposed Paper XX subject tag. Final per-unit tags await the manuscript.",
 "",
 "The exact selected-ID search finds only geo-Ka and geo-Kf in "
 "PLACEMENT_ROWS; the complete decided geo-Kf row records no single whole "
 "Stacks match for the compound theorem and an external Hall–Rydh input. "
 "No absent placement row is fabricated.",
 "",
 "## Next mapping needs",
 "",
 "1. Read the final complete manuscript, including ancillary known "
 "classification, free-action, relative-moduli and curve statements.",
 "2. Compare main B's chosen topology and Galois qualification against all "
 "of geo-Ka before any whole-same decision.",
 "3. Keep geo-Kg and SA23-1317 compound; record C/D as clause coverage, "
 "and retain the III.C finite-constant clause.",
 "4. Preserve all 34 historical associations with source-locator "
 "qualification and distinguish the one shared historical finite run.",
 "5. Finalize exact native homes, proof dependencies and object/question "
 "tags only from the frozen target. Current positive Stacks comparisons "
 "are ingredients or special cases, not a broad novelty assertion.",
 ""
]
(OUT / (PREFIX + "identity_review_provisional.md")).write_text("\n".join(review))

receipt = {
    "recorded_utc": STAMP, "reviewer": WHO,
    "selected_source_identities": 19, "historical_associations": 34,
    "research_associations": 18, "dossier_associations": 16,
    "central_mutations": 0, "same_links_committed": 0,
    "question_settlements": 0, "mathematical_programs_run": 0,
    "raw_cache_outside_deliverables":
        "work/paper20/F01_source_records.jsonl",
    "scope": "Provisional source-only comparison and physical containment audit",
    "current_manuscript_status": "not supplied/read; target equality not frozen",
    "outputs": {
        str(p.relative_to(ROOT)): sha(p.read_bytes())
        for p in sorted(OUT.glob(PREFIX + "*")) if p.is_file()
        and p.name != PREFIX + "source_audit_receipt.json"
    }
}
write_json("source_audit_receipt", receipt)
print(json.dumps({k: receipt[k] for k in [
    "selected_source_identities", "historical_associations",
    "central_mutations", "same_links_committed"]}))
