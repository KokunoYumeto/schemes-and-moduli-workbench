#!/usr/bin/env python3
"""Seal the new review and sparse successor without modifying prior seals."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import stat

OUT = Path(__file__).resolve().parent
REVIEW = OUT.parent / 'VOL_III_D_SCHEMES_19_native_full_review'
ORIGINAL = OUT.parent / 'VOL_III_D_SCHEMES_19_native_exports'
P = 'VOL_III_D_SCHEMES_19_'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
original_manifest = ORIGINAL / (P + 'native_SHA256SUMS.txt')
assert sha(original_manifest) == 'b34212123b55e167b5fc39e2fc8789fc2076cdd3de6f69658f07cf43b17c9aef'
for line in original_manifest.read_text().splitlines():
    expected, name = line.split('  ', 1)
    path = ORIGINAL / name
    assert sha(path) == expected and stat.S_IMODE(path.stat().st_mode) == 0o444
assert stat.S_IMODE(original_manifest.stat().st_mode) == 0o444
old_receipt = json.loads((ORIGINAL / (P + 'native_final_receipt.json')).read_text())
for suffix, expected in old_receipt['earlier_sealed_files_reverified_unchanged_and_mode_0444'].items():
    path = OUT.parent / (P + suffix)
    assert sha(path) == expected and stat.S_IMODE(path.stat().st_mode) == 0o444

accepted_bytes = {
    'successor_generator.py': 'eb7ae6f1c3a9850ba0ad15d3d05c55986b82c27ba76be3df79fa33b5f572565b',
    'successor_delta.diff': '25770c950b6d301cfad49901d1b7e8814437b74ba43f2499d25bd1ace452e901',
    'successor_mapping.json': 'aac4201cb44493463033fe079849edee4d7cd56efdc8a5bfa4a6d07c0f34ecfb',
    'successor_order.json': 'd68419c568fd2d65f2d48729b8ae53b6374a2a8dd4d11c663ff017c61ce1ec4b',
}
for suffix, expected in accepted_bytes.items():
    assert sha(OUT / (P + suffix)) == expected
mapping = json.loads((OUT / (P + 'successor_mapping.json')).read_text())
verification = json.loads((OUT / (P + 'successor_verification.json')).read_text())
compile_result = json.loads((OUT / (P + 'successor_compile.json')).read_text())
read_record = json.loads((REVIEW / (P + 'full_review.json')).read_text())
assert len(mapping) == 22 and read_record['unit_count'] == 22
assert sum(u['successor_changed'] for u in mapping) == 12
assert verification['all_equation_expressions_matched_V3']
assert verification['equation_anchors_compared'] == 250
assert verification['pre_existing_188_and_central_tables_unchanged']
assert compile_result['exit_code'] == 0
assert not compile_result['overfull_pt']
assert not compile_result['unresolved_references_or_citations']
for unit in mapping:
    assert sha(Path(unit['effective_staged_path'])) == unit['unit_sha256']
    assert sha(Path(unit['original_staged_path'])) == unit['original_unit_sha256']
for folder in (OUT, REVIEW):
    forbidden = [str(p) for p in folder.rglob('*') if p.is_file() and
                 p.suffix in {'.pdf', '.fmt', '.map', '.aux', '.fls', '.fdb_latexmk', '.out'}]
    assert not forbidden, forbidden

event_counts = {}
for folder, suffix, expected in [(REVIEW, 'full_review_CHECK_EVENTS.tsv', 22),
                                  (OUT, 'successor_CHECK_EVENTS.tsv', 13)]:
    with (folder / (P + suffix)).open() as f:
        reader = csv.DictReader(f, delimiter='\t')
        assert reader.fieldnames == ['event_id','statement_id','date','who','type','scope','outcome','record_at']
        rows = list(reader)
    assert len(rows) == expected
    event_counts[suffix] = len(rows)

def seal(folder, receipt_suffix, manifest_suffix, receipt):
    receipt_path = folder / (P + receipt_suffix)
    manifest_path = folder / (P + manifest_suffix)
    assert not receipt_path.exists() and not manifest_path.exists()
    payload = sorted(p for p in folder.rglob('*') if p.is_file())
    receipt['sealed_at_utc'] = now
    receipt['payload_sha256_before_receipt'] = {str(p.relative_to(folder)): sha(p) for p in payload}
    receipt_path.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + '\n')
    payload.append(receipt_path)
    payload.sort()
    manifest_path.write_text(''.join(sha(p) + '  ' + str(p.relative_to(folder)) + '\n' for p in payload))
    for path in payload + [manifest_path]:
        path.chmod(0o444)
    for line in manifest_path.read_text().splitlines():
        expected, name = line.split('  ', 1)
        path = folder / name
        assert sha(path) == expected and stat.S_IMODE(path.stat().st_mode) == 0o444
    return {'receipt_path': str(receipt_path), 'receipt_sha256': sha(receipt_path),
            'manifest_path': str(manifest_path), 'manifest_sha256': sha(manifest_path),
            'manifest_entries': len(payload), 'all_regular_files_mode_0444': True}

review_seal = seal(REVIEW, 'full_review_receipt.json', 'full_review_SHA256SUMS.txt', {
    'status': 'SEALED NEW SOURCE-AWARE FULL REVIEW; no retroactive credit',
    'original_manifest_sha256': sha(original_manifest),
    'original_sealed_native_full_read_count': 22,
    'scope': 'Every original native context, statement and proof; complete V3 and exporter; all references and proof transfers',
    'new_targeted_proof_check_events': 22,
    'prior_two_whole_unit_reads_remain_separate': True,
    'earlier_original_11_events_modified': False,
    'collaborative_source_aware_same_model': True,
    'different_model_human_or_formal_verification_claimed': False,
    'successor_mapping_sha256': accepted_bytes['successor_mapping.json'],
})
successor_seal = seal(OUT, 'successor_final_receipt.json', 'successor_SHA256SUMS.txt', {
    'status': 'SEALED SPARSE SUCCESSOR; root bounded-delta review passed, local verification passed; central integration remains separate',
    'original_manifest_path': str(original_manifest),
    'original_manifest_sha256': sha(original_manifest),
    'source_V3_sha256': 'f69fa49d2171bd4457001b45a4821950c5a0cdd42b67a8cea4962afc59528471',
    'bibliography_sha256': '85662ccea791abdde3acee005087272b43106576abbd28b8d0067b66645aff93',
    'effective_bibliography_path': str(ORIGINAL / 'native/sites-cohomology/sites-cohomology.bib'),
    'effective_unit_count': 22, 'changed_units_here': 12, 'unchanged_units_in_original_seal': 10,
    'effective_paths_and_hashes': [{k: u[k] for k in ('native_label', 'original_staged_path',
         'original_unit_sha256', 'effective_staged_path', 'unit_sha256', 'successor_changed')} for u in mapping],
    'root_accepted_code_diff_mapping_order_hashes': accepted_bytes,
    'root_review_evidence': 'Parent reported complete 253-line generator and 362-line diff reading and exact hash agreement, and approved the bounded changes before final compile/seal.',
    'candidate_mapping_status': 'The accepted candidate mapping bytes are retained unchanged; this receipt supersedes their administrative candidate status only.',
    'full_original_review_seal': review_seal,
    'complete_final_changed_file_read_count': 12,
    'complete_changed_file_read_window_utc': ['2026-11-30 08:10:02 UTC', '2026-11-30 08:10:48 UTC'],
    'new_successor_targeted_proof_check_events': 12,
    'new_successor_administrative_event_count': 1,
    'event_table_counts': event_counts,
    'unique_anchor_count': 272, 'unique_equation_anchor_count': 250,
    'all_250_retained_equation_expressions_match_V3': True,
    'intentional_context_map_arrow_cases': 15,
    'eight_removed_unused_anchors_have_zero_references': True,
    'all_effective_references_resolve_and_dependency_graph_is_acyclic': True,
    'local_harness_compile': compile_result,
    'actual_upstream_Stacks_Make': 'not performed by this worker; inventory proposed integration remains a distinct event',
    'runtime_cache_and_PDF_location': 'work/paper19_blind/native_successor_build/ and prior task-local work/paper19_blind/native_export_build/tex_cache/',
    'prior_53_file_seal_and_seven_earlier_sealed_records_unchanged': True,
    'pre_existing_188_and_central_tables_unchanged': True,
    'central_RECORDS_homes_or_accepted_units_written': False,
    'permanent_tags_minted': False,
    'mathematical_hypotheses_or_conclusions_changed': False,
})
print(json.dumps({'sealed_at_utc': now, 'review': review_seal, 'successor': successor_seal,
                 'full_review_events_sha256': sha(REVIEW / (P + 'full_review_CHECK_EVENTS.tsv')),
                 'successor_events_sha256': sha(OUT / (P + 'successor_CHECK_EVENTS.tsv')),
                 'successor_compile_sha256': sha(OUT / (P + 'successor_compile.json'))}, indent=2))
