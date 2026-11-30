#!/usr/bin/env python3
"""Verify the proposed 210-unit assembly without importing its assembler.

This verifies byte preservation and actual build artifacts. It neither reviews
mathematics nor accepts staged native units. All writes are to this helper's
own proposal snapshot; original and central inputs are read only.
"""
from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import json
import re
import stat
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
D = BASE / 'deliverables'
OUT = D / 'records/native_assembly/proposed210'
SNAPSHOT = 'proposed-210-34a617170b58'
DEST = OUT / SNAPSHOT
WORK = BASE / 'work/native_assembly/proposed210' / SNAPSHOT
SOURCE = BASE / 'source/stacks/source'
WHO = ('GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed '
       'by runtime; 29–30 November2026')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def check_list(rows, root):
    for row in rows:
        path = root / row['path']
        assert path.is_file(), str(path)
        assert digest(path) == row['sha256'], str(path)
        if 'bytes' in row:
            assert path.stat().st_size == row['bytes'], str(path)
    return len(rows)


def verify(checked_at):
    config = load(OUT / 'proposal_inputs.json')
    assembly = load(DEST / 'assembly.json')
    build = load(DEST / 'build.json')
    inputs = load(DEST / 'input_hashes.json')
    upstream = load(DEST / 'upstream_hashes.json')
    order = load(DEST / 'unit_order.json')
    guards = config['guards']
    guard_count = check_list(guards, D)
    input_count = check_list(inputs, D)
    source_count = check_list(upstream, SOURCE)
    assert guard_count == 337 and input_count == 240 and source_count == 154
    assert assembly['units'] == 210 and len(order) == 210
    assert assembly['accepted_input_units'] == 188
    assert assembly['staged_paper19_units'] == 22
    assert not assembly['logical_proof_dag_certified']

    records_path = OUT / 'proposed_RECORDS.jsonl'
    assert digest(records_path) == config['proposed_records_sha256']
    records = [json.loads(x) for x in records_path.read_text().splitlines()]
    accepted_path = OUT / 'accepted188_RECORDS_snapshot.jsonl'
    accepted = [json.loads(x) for x in accepted_path.read_text().splitlines()]
    assert digest(accepted_path) == config['accepted_records_sha256']
    assert records[:188] == accepted and len(accepted) == 188
    by_label = {r['label']: r for r in records}
    proposed = set(config['proposed_labels'])
    assert len(by_label) == 210 and len(proposed) == 22

    chapter_path = DEST / 'vol-iii-d-schemes.tex'
    chapter = chapter_path.read_bytes()
    assert digest(chapter_path) == assembly['chapter_sha256']
    lines = chapter.splitlines(keepends=True)
    offsets = [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line))
    rows = []
    anchors = {}
    seen = set()
    for position, item in enumerate(order, 1):
        label = item['label']
        assert label not in seen and item['order'] == position
        seen.add(label)
        record = by_label[label]
        assert record['unit_file'] == item['unit_file']
        assert record['extends_chapter'] == item['extends_chapter']
        unit = D / item['unit_file']
        content = unit.read_bytes()
        assert digest(unit) == item['unit_sha256']
        first, last = item['assembly_first_line'], item['assembly_last_line']
        start = offsets[first - 1]
        stop = start + len(content)
        assert chapter[start:stop] == content, label
        complete_lines = b''.join(lines[first - 1:last])
        assert complete_lines in (content, content + b'\n'), label
        assert chapter.count(('% Input unit ' + str(position) + ': ' + label
                              + '\n').encode()) == 1
        labels = re.findall(rb'\\label\{([^}]+)\}', content)
        labels = [x.decode() for x in labels]
        assert [x for x in labels if not x.startswith('equation-')] == [label]
        if label in proposed:
            assert labels[1:] == config['paper19_equation_anchors'][label]
            assert all(x.startswith('equation-equivariant-')
                       for x in labels[1:])
        else:
            assert all(x == label or x.startswith('equation-' + label + '-')
                       for x in labels)
        for anchor in labels:
            assert anchor not in anchors, anchor
            anchors[anchor] = label
        rows.append({
            'order': position, 'label': label,
            'input_scope': 'staged XIX' if label in proposed else 'accepted 188',
            'native_home': record['extends_chapter'],
            'unit_file': item['unit_file'], 'unit_sha256': digest(unit),
            'unit_bytes': len(content), 'first_line': first, 'last_line': last,
            'byte_start_inclusive': start, 'byte_stop_exclusive': stop,
            'exact_embedded_bytes': True,
        })
    assert len(seen) == 210 and len(anchors) == 635
    assert sum(r['input_scope'] == 'staged XIX' for r in rows) == 22

    stage_counts = {}
    for stem, expected in [
        ('VOL_III_D_SCHEMES_19_native_exports', 53),
        ('VOL_III_D_SCHEMES_19_native_successor', 30),
    ]:
        root = D / 'records/coinduction_blind' / stem
        files = [p for p in root.rglob('*') if p.is_file()]
        assert len(files) == expected
        assert all(stat.S_IMODE(p.stat().st_mode) == 0o444 for p in files)
        guarded = [g for g in guards if g['path'].startswith(
            'records/coinduction_blind/' + stem + '/')]
        assert len(guarded) == expected
        stage_counts[stem] = {'guarded_files': expected, 'all_modes': '0444'}

    assert build['make_exit_code'] == 0
    assert build['expected_auxiliary_targets'] == 118
    assert build['completed_auxiliary_targets'] == 118
    assert build['auxiliary_targets_executed_this_attempt'] == 2
    assert build['bibtex_target_complete'] and build['pages'] == 180
    for key in ['missing_auxiliary_targets', 'undefined_references_or_citations',
                'overfull_pt', 'multiply_defined_label_warnings',
                'duplicate_pdf_destination_identifiers']:
        assert not build[key], key
    assert build['duplicate_pdf_destination_warning_count'] == 0
    assert digest(DEST / 'assembly.json') == build['assembly_sha256']
    helper = D / 'checks/code/VOL_III_D_SCHEMES_native_assembly_proposed210.py'
    assert digest(helper) == build['helper_sha256']
    pdf = WORK / 'upstream/vol-iii-d-schemes.pdf'
    assert digest(pdf) == build['pdf_sha256']
    assert digest(BASE / build['full_trial_log']) == build['full_trial_log_sha256']
    for name, expected in build['scratch_diagnostic_artifact_hashes'].items():
        path = WORK / name if name == 'registration.json' else WORK / 'upstream' / name
        assert digest(path) == expected, name
    assert digest(WORK / 'upstream/vol-iii-d-schemes.tex') == digest(chapter_path)
    assert digest(WORK / 'upstream/vol-iii-d-schemes.bib') == digest(
        DEST / 'vol-iii-d-schemes.bib')
    changed_copy_files = [r['path'] for r in upstream
                          if digest(WORK / 'upstream' / r['path']) != r['sha256']]
    assert set(changed_copy_files) == {'Makefile', 'preamble.tex', 'chapters.tex'}

    history = OUT / 'initial_clean_trial'
    first = load(history / 'build.json')
    assert first['make_exit_code'] == 0 and first['pages'] == 180
    assert first['auxiliary_targets_executed_this_attempt'] == 118
    preservation = load(history / 'preservation_receipt.json')
    for path, expected in preservation['deliverable_metadata'].items():
        assert digest(D / path) == expected, path
    for path, expected in preservation['scratch_initial_inputs_and_pdf'].items():
        assert digest(BASE / path) == expected, path
    old_chapter = WORK / 'initial_clean_trial/vol-iii-d-schemes.tex'
    expected_correction = old_chapter.read_bytes().replace(
        b'This original AI-written trial assembles188 accepted native units and22',
        b'This original AI-written trial assembles 188 accepted native units and 22')
    assert expected_correction == chapter
    old_helper = WORK / 'initial_clean_trial/VOL_III_D_SCHEMES_native_assembly_proposed210.py'
    assert old_helper.read_bytes().replace(
        b'This original AI-written trial assembles188 accepted native units and22',
        b'This original AI-written trial assembles 188 accepted native units and 22'
    ) == helper.read_bytes()

    report = {
        'verified_at_utc': checked_at, 'snapshot': SNAPSHOT,
        'result': 'PASS: byte and build integration checks only; no acceptance or proof event',
        'guard_paths_verified': guard_count,
        'assembly_inputs_verified': input_count,
        'original_upstream_files_verified': source_count,
        'isolated_copy_only_changed_upstream_files': changed_copy_files,
        'accepted_records_preserved': 188,
        'accepted_units_exactly_embedded': 188,
        'staged_units_exactly_embedded': 22,
        'embedded_byte_intervals_verified': 210,
        'primary_labels_unique': 210, 'secondary_equation_anchors_unique': 425,
        'old_equation_anchor_rule_retained': True,
        'staged_equation_anchors_matched_to_actual_per_unit_list': True,
        'sealed_stage_integrity': stage_counts,
        'original_export_stage_files_unchanged': 53,
        'successor_stage_files_unchanged': 30,
        'successor_override_units': 12, 'effective_original_stage_units': 10,
        'prior_188_assembly_guard_files_preserved': sum(
            g['path'].startswith('records/native_assembly/accepted-188-') for g in guards),
        'actual_make_attempts': [
            {'role': 'initial clean fresh trial; wrapper prose spacing gate',
             'metadata': str((history / 'build.json').relative_to(D)),
             'exit_code': 0, 'auxiliary_targets_executed': 118,
             'pdf_sha256': first['pdf_sha256']},
            {'role': 'final wrapper spacing correction; incremental trial',
             'metadata': str((DEST / 'build.json').relative_to(D)),
             'exit_code': 0, 'auxiliary_targets_executed': 2,
             'pdf_sha256': build['pdf_sha256']},
        ],
        'failed_actual_make_attempts': 0,
        'final_pages': 180, 'final_pdf_sha256': build['pdf_sha256'],
        'final_build_sha256': digest(DEST / 'build.json'),
        'final_assembly_sha256': digest(DEST / 'assembly.json'),
        'wrapper_delta_exactly_two_word_spaces': True,
        'native_math_changed': False, 'central_mutations': False,
        'source_mutations': False, 'new_proof_events': 0, 'new_same_links': 0,
        'proposed210_accepted': False, 'current_worker': WHO,
        'limits': [
            'Reference-order constraints are not a certified mathematical dependency DAG.',
            'Visual review is recorded separately and covers only named final pages.',
            'The target is one extension chapter, not the complete Stacks book.',
            'The 22 native units remain proposed until the parent accepts and commits them.',
            'Historical source and check metadata are preserved, not reverified as mathematics.',
        ],
    }
    with (DEST / 'embedded_unit_verification.tsv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    report['embedded_unit_verification_sha256'] = digest(
        DEST / 'embedded_unit_verification.tsv')
    (DEST / 'final_integrity.json').write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({
        'verified': 210, 'guards': guard_count, 'source_files': source_count,
        'integrity_sha256': digest(DEST / 'final_integrity.json'),
        'embedded_rows_sha256': report['embedded_unit_verification_sha256'],
    }, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verified-at', default=datetime.datetime.now(
        datetime.timezone.utc).isoformat())
    verify(parser.parse_args().verified_at)
