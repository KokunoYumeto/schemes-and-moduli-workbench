#!/usr/bin/env python3
"""Validate the final staging receipt and seal this export without central writes."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import stat

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
PREFIX = 'VOL_III_D_SCHEMES_19_'
digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
load = lambda n: json.loads((OUT / (PREFIX + n)).read_text())
receipt_path = OUT / (PREFIX + 'native_final_receipt.json')
manifest_path = OUT / (PREFIX + 'native_SHA256SUMS.txt')
assert not receipt_path.exists() and not manifest_path.exists(), 'Already sealed'

source = ROOT / 'papers/19_equivariant_cohomology'
paper = source / (PREFIX + 'equivariant_cohomology.tex')
bib = source / (PREFIX + 'references.bib')
assert digest(paper) == 'f69fa49d2171bd4457001b45a4821950c5a0cdd42b67a8cea4962afc59528471'
assert digest(bib) == '85662ccea791abdde3acee005087272b43106576abbd28b8d0067b66645aff93'
mapping = load('native_mapping.json')
validation = load('native_validation.json')
build = load('native_compile.json')
stage = load('native_stage_receipt.json')
assert len(mapping) == 22
assert validation['unit_count'] == 22
assert validation['pre_existing_188_guard_matches']
assert validation['native_first_resolution_conditional_I_preserved']
assert validation['generic_essential_image_bounded_roof_present']
assert not validation['runtime_caches_or_PDFs_in_export_tree']
assert not validation['lines_above_80']
assert build['exit_code'] == 0 and build['pdf_exists']
assert not build['unresolved_references_or_citations']
assert not build['overfull_pt']
assert stage['native_dependency_graph_acyclic'] and stage['all_references_resolved']
assert stage['generator_sha256'] == digest(OUT / (PREFIX + 'export_generator.py'))
assert validation['checker_sha256'] == digest(OUT / (PREFIX + 'validate_exports.py'))
for unit in mapping:
    assert digest(OUT / unit['staged_file']) == unit['unit_sha256']

earlier = {
    'original_reconstruction.md': '3efdb63e49ca056f15f8ada5ff0b6c171d91a5a12a67d76dd2c6329636ac86c3',
    'exposure_log.md': '07c7418d3ef0bf3832abda39dba3ebeab8b7a2310308b9ba557a3681f3292edf',
    'administrative_record.md': 'e7b16830cb0fdf29ca625e1145161fe624033f9b68d7716f4670433b3d5e3487',
    'SHA256SUMS.txt': '785e00dbe598effaec8afeca42142484e747791e81965b0b7598d3a132e7cc18',
    'source_aware_comparison.md': '23c2aaa281e1b5af0d0ab5c24f913ec7299a876fed2bd449b3e3b3f20983e4a1',
    'source_aware_exposure_log.md': 'd56352951e2449081dde1a083e0dd8c4756bde90851f737c10a14fa6f69f9deb',
    'source_aware_SHA256SUMS.txt': 'bce6c212e7ddecc55f41c764ff38504fb6a6d28feb334333feca6e2228f0a92e',
}
for suffix, expected in earlier.items():
    p = OUT.parent / (PREFIX + suffix)
    assert digest(p) == expected
    assert stat.S_IMODE(p.stat().st_mode) == 0o444

events_path = OUT / (PREFIX + 'actual_CHECK_EVENTS.tsv')
with events_path.open() as f:
    reader = csv.DictReader(f, delimiter='\t')
    assert reader.fieldnames == ['event_id', 'statement_id', 'date', 'who', 'type', 'scope', 'outcome', 'record_at']
    events = list(reader)
assert len(events) == 11
assert sum(r['type'] == 'independent-re-proof' for r in events) == 5
assert sum('native-read-' in r['event_id'] for r in events) == 2

files_before_receipt = sorted(p for p in OUT.rglob('*') if p.is_file())
receipt = {
    'status': 'SEALED LOCAL STAGING; root acceptance and proposed upstream integration remain separate',
    'sealed_at_utc': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC'),
    'author': '/root/coinduction_blind; GPT-6 Astra (OpenAI), ChatGPT Pro mode; runtime identity GPT-6 Astra Pro; effort not exposed',
    'paper_version': 'V3',
    'paper_sha256': digest(paper),
    'bibliography_sha256': digest(bib),
    'unit_count': len(mapping),
    'proposed_home': 'sites-cohomology',
    'native_mapping_schema': 'JSON list; paper_label, native_label, kind, eid, staged_file, unit_file, proof/context dependencies, source scopes, unit and source hashes',
    'unique_anchor_count': validation['unique_anchor_count'],
    'unique_equation_anchor_count': validation['unique_equation_anchor_count'],
    'native_dependency_graph_acyclic': True,
    'all_references_resolved': True,
    'scope_repairs': [
        'First-resolution bar resolution retains goodness and one-sidedness without (I); (I) is conditional for its Ext/RHom clauses.',
        'Abstract essential-image proof uses a bounded roof in D^b; arbitrary abelian categories need no injective replacement.',
    ],
    'verification_scope': {
        'local_standalone_LaTeX_harness': build,
        'actual_upstream_Stacks_Make': 'not performed by this worker; proposed integration is a distinct later event',
        'final_native_complete_readings_by_this_worker': validation['two_fully_read_final_native_files'],
        'twenty_two_native_mathematical_checks_claimed': False,
        'actual_events': 11,
        'original_statement_only_main_reproofs': 5,
        'root_final_native_review': 'separate event; not claimed by this receipt',
    },
    'earlier_sealed_files_reverified_unchanged_and_mode_0444': earlier,
    'pre_existing_188_guard_matches': True,
    'central_RECORDS_homes_or_accepted_unit_writes': False,
    'permanent_tags_minted': False,
    'runtime_cache_and_verification_PDF_location': 'work/paper19_blind/native_export_build/',
    'build_failure_history_preserved': 'history/; bare missing-format environment failure plus corrected exporter syntax failures',
    'generation_stage_receipt_status': 'The earlier generation receipt is retained; this final receipt supersedes its compile-pending status only.',
    'file_sha256_before_final_receipt': {str(p.relative_to(OUT)): digest(p) for p in files_before_receipt},
    'unit_sha256': {u['native_label']: u['unit_sha256'] for u in mapping},
}
receipt_path.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + '\n')
manifest_files = sorted(p for p in OUT.rglob('*') if p.is_file() and p != manifest_path)
manifest_path.write_text(''.join(digest(p) + '  ' + str(p.relative_to(OUT)) + '\n' for p in manifest_files))
for p in OUT.rglob('*'):
    if p.is_file():
        p.chmod(0o444)
for p in OUT.rglob('*'):
    if p.is_file():
        assert stat.S_IMODE(p.stat().st_mode) == 0o444
print(json.dumps({
    'sealed_at_utc': receipt['sealed_at_utc'],
    'manifest_entries': len(manifest_files),
    'manifest_sha256': digest(manifest_path),
    'receipt_sha256': digest(receipt_path),
    'mapping_sha256': digest(OUT / (PREFIX + 'native_mapping.json')),
    'events_sha256': digest(events_path),
}, indent=2))
