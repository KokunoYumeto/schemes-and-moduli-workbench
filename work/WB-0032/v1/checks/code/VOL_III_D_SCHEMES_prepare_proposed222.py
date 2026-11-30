#!/usr/bin/env python3
"""Guarded preparation of accepted210 plus sealed Paper XX12.

Default is a read-only dry run. --prepare writes only this workflow's own
metadata, never central RECORDS, a native unit, paper or source carrier.
It does not execute Make or create a mathematical check/equality event.
"""
from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
D = BASE / 'deliverables'
OUT = D / 'records/native_assembly/proposed222'
PRIOR = D / 'records/native_assembly/proposed210'
PRIOR_FINAL = PRIOR / 'proposed-210-34a617170b58'
WHO = ('GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed '
       'by runtime; 29–30 November2026')
EXPECTED_RECORDS = '6ba3e968080157bc2a8b261f5510df1ea43bb55597f6f3cf12a450fade083d48'
EXPECTED_210_HELPER = '38e33fcc5cd4dd2efd61f2cf379e8c5f8877b1d2435b9fa4a2ddec6ce77f6810'
EXPECTED_188_HELPER = '640266b4a34b61a3f6131957790bb4d5a377a026a0e21e0f73093c6dd570f1bd'
EXPECTED_210_COMPLETION = '10fd5471c48e588a957f7924e042db297230e7695b87b3a35e54510a234dec33'
EXPECTED_V2 = '036f547c6999486b037f7ef2b66e8c559e5da9689d7ffff37d8e903e14637ddd'
OUTLINE = D / 'checks/records/sa23_audit/PAPER20/VOL_III_D_SCHEMES_PAPER20_unit_outline_v2.tsv'
EXPECTED_OUTLINE = '262e0ef7e63c678304572efe32940ea4eb6bfe06d45106f7459035097f39fe02'
CREDIT_ADDENDUM = D / 'checks/records/sa23_audit/PAPER20/VOL_III_D_SCHEMES_PAPER20_rigidity_metadata_addendum.json'
CREDIT_ADDENDUM_SHA = 'a220437d89e9e24bce805039f5d258f6a54656a3afdfbf341e6c9b7a6f0051e7'
CREDIT_ADMISSION = D / 'checks/records/paper20_root/VOL_III_D_SCHEMES_20_mapping_root_successor.json'
CREDIT_ADMISSION_SHA = 'b2763ab6178abdc914c862fe3ae87f6663e1c94c001b169abf0ff96104c811d3'
ALLOWED = {'theorem', 'proposition', 'lemma', 'definition', 'example', 'remark', 'section'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rel(path):
    return str(path.resolve().relative_to(D))


def load(path):
    return json.loads(path.read_text())


def locate(value):
    path = Path(value)
    return path.resolve() if path.is_absolute() else (D / path).resolve()


def bib_entries(raw):
    """Read only ordinary brace-delimited bibliography entries."""
    result = {}
    position = 0
    while match := re.search(r'@([A-Za-z]+)\s*\{\s*([^,]+),', raw[position:]):
        start = position + match.start()
        stop = position + match.end()
        depth = 1
        while depth and stop < len(raw):
            if raw[stop] == '{' and raw[stop - 1] != '\\':
                depth += 1
            elif raw[stop] == '}' and raw[stop - 1] != '\\':
                depth -= 1
            stop += 1
        assert depth == 0
        key = match.group(2).strip()
        assert key not in result, key
        result[key] = raw[start:stop]
        position = stop
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--stage', required=True, type=locate)
    for key in ('mapping', 'manifest', 'receipt', 'order'):
        parser.add_argument('--' + key, required=True, type=locate)
        parser.add_argument('--' + key + '-sha256', required=True)
    parser.add_argument('--prepare', action='store_true')
    args = parser.parse_args()
    stage = args.stage
    assert stage.is_relative_to(D / 'records/quotient_blind/PAPER20_NATIVE')
    guards = {}

    def guard(path, expected=None):
        value = sha(path)
        if expected is not None:
            assert value == expected, str(path)
        guards[rel(path)] = value
        return value

    for key in ('mapping', 'manifest', 'receipt', 'order'):
        path = getattr(args, key)
        assert path.is_relative_to(stage), str(path)
        guard(path, getattr(args, key + '_sha256'))
        assert path.stat().st_mode & 0o222 == 0, ('unsealed input', path)
    listed = []
    for line in args.manifest.read_text().splitlines():
        if not line.strip():
            continue
        expected, name = line.split(None, 1)
        path = (stage / name.strip().lstrip('*')).resolve()
        assert path.is_relative_to(stage), str(path)
        guard(path, expected)
        listed.append(rel(path))
    assert len(listed) == len(set(listed))
    stage_files = [p for p in sorted(stage.rglob('*')) if p.is_file()]
    for path in stage_files:
        assert path.stat().st_mode & 0o222 == 0, ('unsealed input', path)
        guard(path)

    # Preserve the accepted historic helpers, assemblies and XIX seals exactly.
    guard(D / 'checks/code/VOL_III_D_SCHEMES_native_assembly_proposed210.py', EXPECTED_210_HELPER)
    guard(D / 'checks/code/VOL_III_D_SCHEMES_native_assembly.py', EXPECTED_188_HELPER)
    completion = PRIOR_FINAL / 'completion_receipt.json'
    guard(completion, EXPECTED_210_COMPLETION)
    for artifact in load(completion)['artifacts']:
        guard(D / artifact['path'], artifact['sha256'])
    history_roots = [PRIOR, D / 'records/native_assembly/accepted-188-a2076c43d31e',
        D / 'records/coinduction_blind/VOL_III_D_SCHEMES_19_native_exports',
        D / 'records/coinduction_blind/VOL_III_D_SCHEMES_19_native_successor']
    for directory in history_roots:
        for path in sorted(directory.rglob('*')):
            if path.is_file():
                guard(path)
    for name in ('prepare_proposed210', 'verify_proposed210', 'seal_proposed210'):
        guard(D / ('code/VOL_III_D_SCHEMES_' + name + '.py'))
    old_config = load(PRIOR / 'proposal_inputs.json')
    old_units = {r['label']: r for r in load(PRIOR_FINAL / 'unit_order.json')}
    pinned_sources = load(PRIOR_FINAL / 'upstream_hashes.json')
    for item in pinned_sources:
        path = BASE / 'source/stacks/source' / item['path']
        assert sha(path) == item['sha256'], item['path']
        assert path.stat().st_size == item['bytes'], item['path']
    record_path = D / 'stacks_units/RECORDS.jsonl'
    guard(record_path, EXPECTED_RECORDS)
    accepted_bytes = record_path.read_bytes()
    accepted = [json.loads(line) for line in accepted_bytes.splitlines() if line.strip()]
    assert len(accepted) == 210 and {r['label'] for r in accepted} == set(old_units)
    for row in accepted:
        guard(D / row['unit_file'], old_units[row['label']]['unit_sha256'])
        assert row['kind'] in ALLOWED
    for path in sorted((D / 'stacks_units').glob('*UNIT_ORDER.txt')):
        guard(path)
    bibliography = {}
    for home in sorted({r['extends_chapter'] for r in accepted}):
        path = D / 'stacks_units' / home / (home + '.bib')
        if path.exists():
            guard(path)
            bibliography[home] = bib_entries(path.read_text())
    # Every bibliography entry actually used in the former210 chapter retains
    # its historical field bytes; unrelated current home bibliography additions
    # do not silently rewrite the cited entries.
    for entry in load(PRIOR_FINAL / 'bibliography_map.json'):
        body = bibliography[entry['home']][entry['original_key']]
        assert hashlib.sha256(body.encode()).hexdigest() == entry['entry_sha256'], entry
    accepted19_bib = D / old_config['paper19_bib_path']
    guard(accepted19_bib)
    guard(D / 'papers/18_derived_adjoints/VOL_III_D_SCHEMES_18_derived_adjoints.tex')
    paper20 = D / 'paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex'
    guard(paper20, EXPECTED_V2)
    guard(OUTLINE, EXPECTED_OUTLINE)
    guard(CREDIT_ADDENDUM, CREDIT_ADDENDUM_SHA)
    guard(CREDIT_ADMISSION, CREDIT_ADMISSION_SHA)
    credit_addendum = load(CREDIT_ADDENDUM)
    assert credit_addendum['target_label'] == 'theorem-rigid-descent'
    assert credit_addendum['paper_tex_sha256'] == EXPECTED_V2
    assert credit_addendum['structural_fields_changed'] == []
    assert load(CREDIT_ADMISSION)['addendum_json_sha256'] == CREDIT_ADDENDUM_SHA
    for path, expected in credit_addendum['accepted_inputs'].items():
        guard(D / path, expected)
    credit_override = credit_addendum['unit_field_overrides']['credit']
    outlines = {r['native_label']: r for r in csv.DictReader(OUTLINE.open(), delimiter='\t')}
    assert len(outlines) == 12
    mapping = load(args.mapping)
    assert isinstance(mapping, list) and len(mapping) == 12
    assert {r['native_label'] for r in mapping} == set(outlines)

    proposals, anchors, bib_paths = [], {}, {}
    for row in mapping:
        label = row['native_label']
        outline = outlines[label]
        assert row['kind'] == outline['native_kind'] and row['kind'] in ALLOWED
        assert row['eid'] == outline['eid']
        assert row['extends_chapter'] == outline['proposed_extends_chapter']
        assert row['unit_file'] == outline['unit_file']
        path = locate(row['effective_staged_path'])
        assert path.is_relative_to(stage)
        guard(path, row['unit_sha256'])
        content = path.read_text()
        labels = re.findall(r'\\label\{([^}]+)\}', content)
        # The exporter specifically promises no additional XX equation labels.
        assert labels == [label], (label, labels)
        anchors[label] = []
        assert row.get('same_as', '') == '', label
        home = row['extends_chapter']
        bib = stage / 'stacks_units' / home / (home + '.bib')
        assert bib.is_file(), bib
        guard(bib)
        bib_paths[home] = rel(bib)
        credit = outline['credit']
        if label == credit_addendum['target_label']:
            assert credit == credit_override['old']
            credit = credit_override['new']
        proposals.append({
            'label': label, 'kind': row['kind'], 'renders': row['eid'],
            'index_eid': [], 'same_as': '', 'credit': credit,
            'provenance': {'assembly_input': rel(args.mapping),
                'unit_writer': 'Preserved in the sealed exporter records.',
                'assembly_worker': WHO},
            'uses': [x.strip() for x in outline['dependencies'].split(';') if x.strip()],
            'checks': [], 'status': 'PROPOSED integration only; no central acceptance or new check',
            'licence': row.get('licence', 'CC0-1.0'), 'extends_chapter': home,
            'unit_file': rel(path), 'proposed_canonical_unit_file': row['unit_file']})
    order = [line.strip() for line in args.order.read_text().splitlines()
             if line.strip() and not line.startswith('#')]
    assert len(order) == 12 and set(order) == set(outlines), order
    rank = {label: i for i, label in enumerate(order)}
    for row in proposals:
        for dependency in row['uses']:
            assert dependency in rank and rank[dependency] < rank[row['label']]
    proposals.sort(key=lambda row: rank[row['label']])
    combined = accepted + proposals
    assert len({r['label'] for r in combined}) == 222
    assert len({r['renders'] for r in combined}) == 222
    encoded = ('\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':'))
                         for r in combined) + '\n').encode()
    guard(Path(__file__).resolve())
    guard(D / 'checks/code/VOL_III_D_SCHEMES_native_assembly_proposed222.py')
    verifier = D / 'checks/code/VOL_III_D_SCHEMES_verify_proposed222.py'
    if verifier.exists():
        guard(verifier)
    config = {
        'prepared_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'status': 'Proposed222 integration only; no central RECORDS mutation',
        'accepted_unit_count': 210, 'proposed_unit_count': 12,
        'accepted_records_sha256': EXPECTED_RECORDS,
        'accepted_records_snapshot': rel(OUT / 'accepted210_RECORDS_snapshot.jsonl'),
        'proposed_records_sha256': hashlib.sha256(encoded).hexdigest(),
        'proposed_labels': [r['label'] for r in proposals],
        'accepted_paper19_labels': old_config['proposed_labels'],
        'accepted_paper19_equation_anchors': old_config['paper19_equation_anchors'],
        'accepted_paper19_bib_path': rel(accepted19_bib),
        'paper20_equation_anchors': anchors,
        'paper20_tex_path': rel(paper20), 'paper20_bibliographies': bib_paths,
        'paper20_macro_definitions': '',
        'paper20_macro_scope': 'No extra macro is supplied; the sealed native files use the pinned native preamble.',
        'stage_root': rel(stage), 'stage_mapping': rel(args.mapping),
        'stage_manifest': rel(args.manifest), 'stage_receipt': rel(args.receipt),
        'stage_order': rel(args.order), 'stage_payload_files_verified': len(listed),
        'stage_regular_files_guarded': len(stage_files),
        'prior210_completion_sha256': EXPECTED_210_COMPLETION,
        'pinned_source_hashes': pinned_sources,
        'credit_override': {'source': rel(CREDIT_ADDENDUM), 'admission': rel(CREDIT_ADMISSION),
            'target': 'theorem-rigid-descent', 'field': 'credit', 'other_record_fields_changed': 0},
        'guards': [{'path': k, 'sha256': v} for k, v in sorted(guards.items())],
        'central_mutations': False, 'accepted_unit_mutations': False,
        'staged_unit_mutations': False, 'new_proof_events': 0, 'new_same_links': 0,
        'current_worker': WHO}
    for name, value in guards.items():
        assert sha(D / name) == value, name
    summary = {'mode': 'prepare' if args.prepare else 'read-only dry run',
        'accepted': 210, 'proposed': 12, 'total': 222, 'guarded_paths': len(guards),
        'stage_payloads': len(listed), 'prior_cited_entries_preserved': 58,
        'proposed_records_sha256': config['proposed_records_sha256'],
        'new_proof_events': 0, 'central_mutations': False}
    if args.prepare:
        OUT.mkdir(parents=True, exist_ok=True)
        targets = ['accepted210_RECORDS_snapshot.jsonl', 'proposed_RECORDS.jsonl', 'proposal_inputs.json']
        assert not any((OUT / name).exists() for name in targets), 'Preserve any previous preparation before a successor.'
        (OUT / targets[0]).write_bytes(accepted_bytes)
        (OUT / targets[1]).write_bytes(encoded)
        (OUT / targets[2]).write_text(json.dumps(config, indent=2, ensure_ascii=False) + '\n')
        summary['config_sha256'] = sha(OUT / targets[2])
        (OUT / 'input_preparation_receipt.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
