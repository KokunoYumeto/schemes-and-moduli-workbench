"""Read-only mechanical checks for the bounded XVIII native-unit audit.

This checks files and metadata. It does not perform the human-readable
mathematical proof comparison recorded separately by the reviewing model.
Only the scratch JSON result is written when this script is run.
"""

from pathlib import Path
import csv
import datetime
import hashlib
import json
import re


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


base = Path("records/sa23_audit/PAPER18")
manifest_path = base / "VOL_III_D_SCHEMES_PAPER18_native_stage_manifest.json"
manifest = json.loads(manifest_path.read_text())
unit_rows = manifest["unit_files"]
texts = {r["native_label"]: Path(r["staged_file"]).read_text() for r in unit_rows}
label_owner = {}
errors = []

assert len(unit_rows) == 29
assert len(texts) == 29
for name, text in texts.items():
    for label in re.findall(r"\\label\{([^}]+)\}", text):
        if label in label_owner:
            errors.append([name, "duplicate-label", label])
        label_owner[label] = name

tag_path = Path("source/stacks/source/tags/tags")
tag_map = {}
for line in tag_path.read_text().splitlines():
    if line and not line.startswith("#") and "," in line:
        tag, long_label = line.split(",", 1)
        tag_map[long_label] = tag

rename = manifest.get("native_corollary_label_change", {})
order = [rename.get(name, name) for name in manifest["order"]]
assert set(order) == set(texts)
assert len(order) == len(set(order))
position = {name: i for i, name in enumerate(order)}
outline_path = base / "VOL_III_D_SCHEMES_PAPER18_unit_outline.tsv"
with outline_path.open() as handle:
    outline_rows = list(csv.DictReader(handle, delimiter="\t"))
outline = {r["native_label"]: r for r in outline_rows}
assert set(outline) == set(texts)

checks = []
external = {}
for row in unit_rows:
    name = row["native_label"]
    text = texts[name]
    unit_errors = []
    digest = sha(row["staged_file"])
    if digest != row["unit_sha256"]:
        unit_errors.append("manifest-hash-mismatch")
    if digest != outline[name]["unit_sha256"]:
        unit_errors.append("outline-hash-mismatch")
    envs = re.findall(
        r"\\begin\{(theorem|lemma|proposition|example|remark|definition|corollary|maintheorem)\}",
        text,
    )
    if len(envs) != 1 or envs[0] not in {
        "theorem", "lemma", "proposition", "example", "remark", "definition"
    }:
        unit_errors.append("primary-environment")
    elif not name.startswith(envs[0] + "-"):
        unit_errors.append("label-kind-prefix")
    primary = re.search(
        r"\\begin\{(?:theorem|lemma|proposition|example|remark|definition)\}\n"
        r"\\label\{([^}]+)\}", text
    )
    if not primary or primary.group(1) != name:
        unit_errors.append("primary-label-placement")
    if text.count(r"\begin{proof}") != 1 or text.count(r"\end{proof}") != 1:
        unit_errors.append("proof-environment-count")
    if "CC0-1.0" not in text:
        unit_errors.append("missing-licence-comment")
    long_lines = []
    label_lines = []
    environment_lines = []
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if len(line) > 80:
            long_lines.append(number)
        if r"\label{" in line and not re.fullmatch(r"\\label\{[^}]+\}", stripped):
            label_lines.append(number)
        if r"\begin{" in line and not re.fullmatch(
            r"\\begin\{[^}]+\}(?:(?:\[[^\]]*\])|(?:\{[^}]*\}))*", stripped
        ):
            environment_lines.append(number)
        elif r"\end{" in line and not re.fullmatch(r"\\end\{[^}]+\}[.,;]?", stripped):
            environment_lines.append(number)
    if long_lines or label_lines or environment_lines:
        unit_errors.append("native-line-style")
    refs = re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", text)
    dependencies = set()
    uses = set()
    for ref in refs:
        if ref in label_owner:
            owner = label_owner[ref]
            if owner != name:
                dependencies.add(owner)
                if position[owner] >= position[name]:
                    unit_errors.append("forward-native-dependency:" + owner)
        elif ref in tag_map:
            external[ref] = tag_map[ref]
            uses.add(tag_map[ref])
        else:
            unit_errors.append("unresolved-reference:" + ref)
    if name in refs:
        unit_errors.append("self-reference-to-unit")
    declared_uses = {
        value.removeprefix("stacks:")
        for value in outline[name]["stacks_uses"].split(" ; ") if value
    }
    if uses != declared_uses:
        unit_errors.append("declared-external-uses-mismatch")
    checks.append({
        "paper_label": row["label"], "native_label": name,
        "eid": outline[name]["eid"], "kind": envs[0],
        "path": row["staged_file"], "unit_file": row["unit_file"],
        "bytes": Path(row["staged_file"]).stat().st_size,
        "sha256": digest, "line_count": len(text.splitlines()),
        "dependencies": sorted(dependencies), "external_tags": sorted(uses),
        "long_lines": long_lines, "label_line_violations": label_lines,
        "environment_line_violations": environment_lines,
        "errors": unit_errors,
    })
    errors.extend([name, error] for error in unit_errors)

paper = Path("papers/18_derived_adjoints")
tex = paper / "VOL_III_D_SCHEMES_18_derived_adjoints.tex"
bib = paper / "VOL_III_D_SCHEMES_18_references.bib"
pdf = tex.with_suffix(".pdf")
expected_paper_hashes = {
    tex: "83465f79741efedf443ce8f5109b1015ad8a12f37648260c44078a81736f917b",
    bib: "4ca67b547c7f9cf9675beb6d7c3e78425d3c88798b710911b79a2b27a362a31d",
    pdf: "488312d56f98abbeb597386cee10485353765d2c363924e7ae32c91188301c45",
}
for path, digest in expected_paper_hashes.items():
    if sha(path) != digest:
        errors.append([str(path), "paper-hash-mismatch"])
paper_text = tex.read_text()
paper_labels = set(re.findall(
    r"\\begin\{(?:maintheorem|theorem|lemma|proposition|corollary|example|definition|remark)\}"
    r"(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}", paper_text
))
assert paper_labels == {r["label"] for r in unit_rows}

prior_path = Path("work/paper18_blind/final_format_preexisting_immutable_hashes.json")
prior = json.loads(prior_path.read_text())
unchanged = []
for entry in prior["files"]:
    path = Path(entry["path"])
    good = sha(path) == entry["sha256"] and oct(path.stat().st_mode & 0o777) == entry["mode"]
    unchanged.append({**entry, "unchanged": good})
    if not good:
        errors.append([str(path), "preexisting-record-changed"])

import fitz
document = fitz.open(pdf)
pdf_text = [page.get_text() for page in document]
uris = sorted({link["uri"] for page in document for link in page.get_links() if "uri" in link})
required_uris = {
    "https://github.com/KokunoYumeto/schemes-and-moduli-workbench",
    "https://github.com/KokunoYumeto/mathematics-workbenches",
}
assert required_uris <= set(uris)
assert len(document) == 25
assert document.metadata["author"] == ""
assert "Théorie de Hodge: III" in pdf_text[-1]
assert "Iii" not in pdf_text[-1]
assert r"\author{}" in paper_text
assert paper_text.count(r"\newcommand{\workbenchurl}") == 1
assert paper_text.count(r"\newcommand{\recordurl}") == 1
assert not re.findall(r"\\(?:input|include)\{([^}]+)\}", paper_text)
assert len(re.findall(r"verification=\{verified\}", bib.read_text())) == 10
assert len(re.findall(r"verification=\{unverified\}", bib.read_text())) == 1
log = tex.with_suffix(".log").read_text()
bad_log = [line for line in log.splitlines() if re.search(
    r"Overfull|undefined|LaTeX Error|Fatal error", line, re.I
)]
assert not bad_log

artifact_paths = [manifest_path, outline_path,
    base / "VOL_III_D_SCHEMES_PAPER18_native_order.json",
    base / "VOL_III_D_SCHEMES_PAPER18_prepared_native_units.json",
    tex, bib, pdf, paper / "BUILD.md", paper / "VOL_III_D_SCHEMES_18_deposit.md",
    paper / "VOL_III_D_SCHEMES_18_derived_adjoints_build.json", tex.with_suffix(".log"),
    Path("checks/records/paper18_root/VOL_III_D_SCHEMES_18_final_bibliography_and_pages.json"),
    Path("records/paper18_root/VOL_III_D_SCHEMES_18_v2_v3_record_link.diff"),
    Path("upload/PROMPT(20261129-152652).md"),
    Path("source/format/STACKS_FORMAT.md"), Path("source/format/ITEM_FORMAT.md"),
    Path("source/stacks/source/documentation/rules"), tag_path]
result = {
    "recorded_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "scope": "Independent read-only byte, syntax, dependency and metadata validation; not a formal proof check.",
    "outcome": "PASS" if not errors else "FAIL", "errors": errors,
    "unit_count": len(checks), "label_count": len(label_owner),
    "order_native_labels": order, "units": checks,
    "external_stacks_labels_and_real_tags": external,
    "artifacts": [{"path": str(p), "bytes": p.stat().st_size, "sha256": sha(p)} for p in artifact_paths],
    "preexisting_records": unchanged,
    "paper_pdf_pages": len(document), "pdf_metadata": document.metadata,
    "paper_urls": uris, "bad_paper_log_lines": bad_log,
    "native_compilation": "Worker-owned harness evidence is reviewed separately; this script runs no compiler.",
    "central_writes_by_this_script": False,
}
out = Path("work/paper18_blind/final_native_format_checks.json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"outcome": result["outcome"], "errors": errors,
                  "units": len(checks), "labels": len(label_owner),
                  "external_tags": len(external), "preserved_records": len(unchanged),
                  "result_path": str(out)}, indent=2))
