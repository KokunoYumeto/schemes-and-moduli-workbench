#!/usr/bin/env python3
"""Check the citation-visible proposed222 successor and preserved first trial.

This program does not import the assembler. Default is read-only structure
verification; --scope build additionally checks the real Make attempt and all
auxiliary prerequisites. --record writes only owned audit outputs. Neither
scope accepts the staged units or creates a mathematical proof/check event.
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime
import hashlib
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
D = BASE / 'deliverables'
OUT = D / 'records/native_assembly/proposed222_visible_refs'
WORK = BASE / 'work/native_assembly/proposed222_visible_refs'
INPUTS = D / 'records/native_assembly/proposed222'
INITIAL = INPUTS / 'proposed-222-dbe9635896a3-ef5e8a20'
INITIAL_RECEIPT_SHA = '049ee54c393bd3c500d3d3d3b1cf0675362bbfae6f704b634ca2975f6a4233a9'
VISIBLE_REFERENCES = {'proposition-torsor-cocycles', 'proposition-proper-bundle-stack', 'proposition-curve-bundle-stack'}
SOURCE = BASE / 'source/stacks/source'
CHAPTER = 'vol-iii-d-schemes'
WHO = ('GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed '
       'by runtime; 29–30 November2026')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def check_list(rows, root):
    for row in rows:
        path = root / row['path']
        assert path.is_file() and sha(path) == row['sha256'], str(path)
        if 'bytes' in row:
            assert path.stat().st_size == row['bytes'], str(path)
    return len(rows)


def bibliography_entries(text):
    result, offset = {}, 0
    while match := re.search(r'@[A-Za-z]+\s*\{\s*([^,]+),', text[offset:]):
        start, end = offset + match.start(), offset + match.end()
        level = 1
        while level and end < len(text):
            if text[end] == '{' and text[end - 1] != '\\':
                level += 1
            if text[end] == '}' and text[end - 1] != '\\':
                level -= 1
            end += 1
        assert level == 0
        key = match.group(1).strip()
        assert key not in result
        result[key] = text[start:end]
        offset = end
    return result


def verify(snapshot, scope, record):
    assert re.fullmatch(r'proposed-222-[0-9a-f]{12}-[0-9a-f]{8}', snapshot)
    dest, scratch = OUT / snapshot, WORK / snapshot
    config = load(INPUTS / 'proposal_inputs.json')
    assert sha(INITIAL / 'initial_completion_receipt.json') == INITIAL_RECEIPT_SHA
    first_trial = load(INITIAL / 'initial_completion_receipt.json')
    check_list(first_trial['artifacts'], D)
    assembly = load(dest / 'assembly.json')
    inputs = load(dest / 'input_hashes.json')
    upstream = load(dest / 'upstream_hashes.json')
    order = load(dest / 'unit_order.json')
    refs = load(dest / 'reference_audit.json')
    counts = {'guarded_inputs': check_list(config['guards'], D),
        'assembly_inputs': check_list(inputs, D),
        'upstream_source_files': check_list(upstream, SOURCE),
        'pinned_source_files': check_list(config['pinned_source_hashes'], SOURCE)}
    assert upstream == config['pinned_source_hashes']
    assert assembly['units'] == 222 and len(order) == 222
    assert assembly['accepted_input_units'] == 210
    assert assembly['staged_paper20_units'] == 12
    assert not assembly['logical_proof_dag_certified']
    record_path = INPUTS / 'proposed_RECORDS.jsonl'
    assert sha(record_path) == config['proposed_records_sha256']
    records = [json.loads(x) for x in record_path.read_bytes().splitlines() if x.strip()]
    accepted_path = INPUTS / 'accepted210_RECORDS_snapshot.jsonl'
    assert sha(accepted_path) == config['accepted_records_sha256']
    assert accepted_path.read_bytes() == (D / 'stacks_units/RECORDS.jsonl').read_bytes()
    accepted = [json.loads(x) for x in accepted_path.read_bytes().splitlines() if x.strip()]
    assert len(accepted) == 210 and records[:210] == accepted
    by = {r['label']: r for r in records}
    proposed, accepted19 = set(config['proposed_labels']), set(config['accepted_paper19_labels'])
    assert len(by) == 222 and len(proposed) == 12 and len(accepted19) == 22
    assert not proposed & accepted19

    chapter_path = dest / (CHAPTER + '.tex')
    chapter = chapter_path.read_bytes()
    assert sha(chapter_path) == assembly['chapter_sha256']
    assert set(assembly['displayed_reference_labels']) == VISIBLE_REFERENCES
    assert chapter.count(b'\\renewenvironment{reference}') == 3
    assert assembly['initial_trial_receipt_sha256'] == INITIAL_RECEIPT_SHA
    lines, offsets = chapter.splitlines(keepends=True), [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line))
    embedded, anchors, observed_refs = [], {}, []
    positions = {r['label']: r['order'] for r in order}
    assert len(positions) == 222
    for position, item in enumerate(order, 1):
        label = item['label']
        assert item['order'] == position and positions[label] == position
        row = by[label]
        assert row['unit_file'] == item['unit_file']
        assert row['extends_chapter'] == item['extends_chapter']
        unit = D / item['unit_file']
        body = unit.read_bytes()
        assert sha(unit) == item['unit_sha256'] and len(body) == item['unit_bytes']
        first, last = item['assembly_first_line'], item['assembly_last_line']
        start, stop = offsets[first - 1], offsets[first - 1] + len(body)
        assert (start, stop) == (item['byte_start_inclusive'], item['byte_stop_exclusive'])
        assert chapter[start:stop] == body, label
        assert b''.join(lines[first - 1:last]) in (body, body + b'\n'), label
        assert chapter.count(f'% Input unit {position}: {label}\n'.encode()) == 1
        text = body.decode()
        labels = re.findall(r'\\label\{([^}]+)\}', text)
        assert [x for x in labels if not x.startswith('equation-')] == [label]
        if label in proposed:
            assert labels == [label] and config['paper20_equation_anchors'][label] == []
        elif label in accepted19:
            assert [x for x in labels if x != label] == config['accepted_paper19_equation_anchors'][label]
            assert all(x == label or x.startswith('equation-equivariant-') for x in labels)
        else:
            assert all(x == label or x.startswith('equation-' + label + '-') for x in labels)
        for anchor in labels:
            assert anchor not in anchors, anchor
            anchors[anchor] = label
        for match in re.finditer(r'\\(?:eq)?ref\{([^}]+)\}', text):
            observed_refs.append((label, match.group(1), text[:match.start()].count('\n') + 1))
        embedded.append({'order': position, 'label': label,
            'input_scope': 'proposed XX' if label in proposed else 'accepted210',
            'native_home': row['extends_chapter'], 'unit_file': item['unit_file'],
            'unit_sha256': sha(unit), 'unit_bytes': len(body),
            'first_line': first, 'last_line': last,
            'byte_start_inclusive': start, 'byte_stop_exclusive': stop,
            'exact_embedded_bytes': True})
    assert len(anchors) == 647 and len(anchors) - len(by) == 425
    assert sum(x['input_scope'] == 'proposed XX' for x in embedded) == 12
    recorded_refs = [(r['unit'], r['source_reference'], r['line']) for r in refs]
    assert collections.Counter(observed_refs) == collections.Counter(recorded_refs)
    constraints = set()
    for row in refs:
        kind = row['classification']
        assert kind != 'unresolved reference'
        if kind.startswith('native proof-environment reference'):
            target = row['target']
        elif kind.startswith('equation in another native unit'):
            target = row['anchor_owner']
        else:
            continue
        assert row['in_proof_environment'] and positions[target] < positions[row['unit']]
        constraints.add((row['unit'], target))
    assert len(constraints) == assembly['distinct_nonself_reference_order_edges']

    bib_path = dest / (CHAPTER + '.bib')
    assert sha(bib_path) == assembly['bibliography_sha256']
    output_entries = bibliography_entries(bib_path.read_text())
    bib_map = load(dest / 'bibliography_map.json')
    assert set(output_entries) == {r['assembly_key'] for r in bib_map}
    for row in bib_map:
        original = bibliography_entries((D / row['source_file']).read_text())[row['original_key']]
        assert hashlib.sha256(original.encode()).hexdigest() == row['entry_sha256']
        renamed = re.sub(r'(@[A-Za-z]+\s*\{\s*)' + re.escape(row['original_key']) + r'(?=\s*,)',
                         lambda m: m.group(1) + row['assembly_key'], original, count=1)
        assert renamed == output_entries[row['assembly_key']]
        assert hashlib.sha256(renamed.encode()).hexdigest() == row['adapted_entry_sha256']
    stage = D / config['stage_root']
    stage_files = [p for p in stage.rglob('*') if p.is_file()]
    assert len(stage_files) == config['stage_regular_files_guarded']
    assert all(p.stat().st_mode & 0o222 == 0 for p in stage_files)
    report = {'verified_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'scope': scope, 'snapshot': snapshot, 'result': 'PASS: structural integration only',
        **counts, 'accepted_records_preserved': 210, 'accepted_units_embedded_exactly': 210,
        'proposed_units_embedded_exactly': 12, 'embedded_byte_intervals': 222,
        'unique_primary_labels': 222, 'unique_secondary_equation_labels': 425,
        'reference_occurrences_reconciled': len(refs), 'reference_order_constraints': len(constraints),
        'logical_proof_dag_certified': False, 'bibliography_entries_checked': len(bib_map),
        'sealed_stage_files_unchanged': len(stage_files),
        'chapter_sha256': sha(chapter_path), 'bibliography_sha256': sha(bib_path),
        'initial_trial_artifacts_preserved': len(first_trial['artifacts']),
        'displayed_reference_unit_labels': sorted(VISIBLE_REFERENCES),
        'proposed222_accepted': False, 'central_mutations': False,
        'accepted_unit_mutations': False, 'staged_unit_mutations': False,
        'attached_source_mutations': False, 'new_mathematical_checks': 0,
        'new_same_links': 0, 'new_tags': 0, 'visual_pages_claimed': [],
        'current_worker': WHO}

    if scope == 'build':
        build = load(dest / 'build.json')
        assert build['make_exit_code'] == 0 and build['all_input_guards_unchanged']
        assert sha(dest / 'assembly.json') == build['assembly_sha256']
        helper = D / 'checks/code/VOL_III_D_SCHEMES_native_assembly_proposed222_visible_refs.py'
        assert sha(helper) == build['helper_sha256']
        for key in ('missing_auxiliary_targets', 'undefined_references_or_citations',
                    'overfull_pt', 'multiply_defined_label_warnings',
                    'duplicate_pdf_destination_identifiers', 'input_guard_mismatches'):
            assert not build[key], key
        assert build['duplicate_pdf_destination_warning_count'] == 0
        assert build['bibtex_target_complete'] and build['pdf_exists']
        copy = scratch / 'upstream'
        assert sha(copy / (CHAPTER + '.pdf')) == build['pdf_sha256']
        assert sha(BASE / build['full_trial_log']) == build['full_trial_log_sha256']
        assert sha(copy / (CHAPTER + '.tex')) == sha(chapter_path)
        assert sha(copy / (CHAPTER + '.bib')) == sha(bib_path)
        typeset = re.findall(r'\\bibitem(?:\[[^]]*\])?\{([^}]+)\}', (copy / (CHAPTER + '.bbl')).read_text())
        assert len(typeset) == 61 and set(typeset) == set(output_entries)
        citation_keys = set()
        for group in re.findall(r'\\citation\{([^}]+)\}', (copy / (CHAPTER + '.aux')).read_text()):
            citation_keys.update(x.strip() for x in group.split(','))
        new_keys = {r['assembly_key'] for r in bib_map if r['home'] == 'moduli-paper20'}
        assert len(new_keys) == 3 and new_keys <= citation_keys
        report['actually_typeset_bibliography_entries'] = len(typeset)
        report['new_moduli_citation_keys_emitted'] = sorted(new_keys)
        changed = [r['path'] for r in upstream if sha(copy / r['path']) != r['sha256']]
        assert set(changed) == {'Makefile', 'preamble.tex', 'chapters.tex'}
        make_text = (copy / 'Makefile').read_text()
        match = re.search(r'^LIJST\s*=\s*(.*?)(?=\n\n)', make_text, re.S | re.M)
        assert match
        expected = set(match.group(1).replace('\\\n', ' ').split()) | {'fdl', 'index'}
        assert CHAPTER in expected and len(expected) == 118
        assert all((copy / (name + '.foo')).is_file() for name in expected)
        assert build['expected_auxiliary_targets'] == len(expected)
        assert build['completed_auxiliary_targets'] == len(expected)
        executed, attempts = set(), []
        for attempt in sorted((scratch / 'attempts').glob('*/build.json')):
            event = load(attempt)
            log = BASE / event['full_trial_log']
            assert sha(log) == event['full_trial_log_sha256']
            names = re.findall(r'^touch ([^\s]+)\.foo\s*$', log.read_text(errors='replace'), re.M)
            executed.update(names)
            attempts.append({'record': str(attempt.relative_to(BASE)),
                'make_exit_code': event['make_exit_code'], 'executed_auxiliary_targets': len(names),
                'pdf_sha256': event['pdf_sha256']})
        assert expected <= executed, sorted(expected - executed)
        report.update({'result': 'PASS: byte-preserving actual upstream Makefile chapter integration',
            'actual_make_attempts': attempts, 'auxiliary_prerequisites': len(expected),
            'all_prerequisites_actually_executed_across_preserved_attempts': True,
            'registered_copy_modified_source_paths': changed,
            'final_pdf_pages': build['pages'], 'final_pdf_sha256': build['pdf_sha256'],
            'build_receipt_sha256': sha(dest / 'build.json'),
            'build_scope': 'One registered extension chapter; not a complete book or tagged edition.',
            'visual_scope': 'No page inspection is claimed by this mechanical verifier.'})
    if record:
        table = dest / ('embedded_unit_verification.tsv' if scope == 'build' else 'structural_embedding.tsv')
        with table.open('w', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=list(embedded[0]), delimiter='\t', lineterminator='\n')
            writer.writeheader()
            writer.writerows(embedded)
        report['embedded_table_sha256'] = sha(table)
        target = dest / ('final_integrity.json' if scope == 'build' else 'structure_integrity.json')
        target.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: v for k, v in report.items() if k != 'actual_make_attempts'}, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--snapshot')
    parser.add_argument('--scope', choices=['assembly', 'build'], default='assembly')
    parser.add_argument('--record', action='store_true')
    args = parser.parse_args()
    snapshot = args.snapshot or load(OUT / 'LATEST.json')['snapshot']
    verify(snapshot, args.scope, args.record)
