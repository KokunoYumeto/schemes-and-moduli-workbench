#!/usr/bin/env python3
"""Apply authored subject routes, preserving every existing mathematical check.

Input: the completed substantive dossier route/comparison tables and the current
central inventory. Output: that inventory plus an exact overlay receipt. This
join neither infers equality nor creates proof checks. Re-running is idempotent.
"""
import argparse, collections, csv, hashlib, json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / 'deliverables'
AUDIT = D / 'records/inventory_work'

def read(path):
    with path.open() as handle:
        reader = csv.DictReader(handle, delimiter='\t')
        return reader.fieldnames, list(reader)

def write(path, fields, records):
    with path.open('w') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    summary = json.loads((AUDIT / 'VOL_III_D_SCHEMES_dossier_route_summary.json').read_text())
    routes = {}
    inputs = []
    for path in sorted(AUDIT.glob('VOL_III_D_SCHEMES_dossier*.tsv')):
        fields, records = read(path)
        if not {'eid', 'volume'} <= set(fields or ()):
            continue
        if not ({'routing_judgment', 'content_comparison'} & set(fields)):
            continue
        inputs.append({'path': str(path.relative_to(D)), 'rows': len(records),
                       'sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
        for item in records:
            assert item['eid'] not in routes, item['eid']
            assert item['volume']
            routes[item['eid']] = (item, str(path.relative_to(D)))
    assert len(routes) == summary['substantively_reviewed_records']
    target = D / 'VOL_III_D_SCHEMES_inventory.tsv'
    original = target.read_bytes()
    fields, inventory = read(target)
    byid = {item['item_id']: item for item in inventory}
    assert len(byid) == len(inventory)
    assert set(routes) <= set(byid), sorted(set(routes) - set(byid))
    changes = []
    protected_count = 0
    documentary_ids = []
    bibliography_apparatus_ids = []
    protected_bibliography_ids = []
    for eid, (route, locator) in routes.items():
        row = byid[eid]
        before = dict(row)
        bibliography = route.get('category') == 'apparatus'
        if bibliography:
            assert route.get('mathematical_claim_present') == 'false', eid
            assert route.get('role') == 'bibliographic source apparatus; no theorem stated', eid
            assert route.get('proposed_inventory_state') == (
                'bibliographic apparatus; canonical access scope read; no new source or proof check'
            ), eid
            assert eid == 'E:DOSSIER_EGA_SGA:ref-' + route['canonical_id'], eid
            bibliography_apparatus_ids.append(eid)
        protected = any(row[key] for key in ['paper', 'printed_label', 'merged_into', 'same_as'])
        protected = protected or row['your_check'].strip() not in {'', 'none yet', 'none'}
        if protected:
            protected_count += 1
            if bibliography:
                assert row['volume'] in {'reference apparatus', route['volume']}, eid
                protected_bibliography_ids.append(eid)
            else:
                assert row['volume'] == route['volume'], (eid, row['volume'], route['volume'])
        if not (protected and bibliography):
            row['volume'] = route['volume']
        marker = 'Dossier full-content route: ' + locator + ' [' + route['canonical_id'] + ']'
        if marker not in row['notes']:
            row['notes'] += (' ; ' if row['notes'] else '') + marker
            row['notes'] += '; routing only, no new proof event or mathematical same relation'
        if not protected:
            judgment = route.get('routing_judgment') or route.get('content_comparison', '')
            gate = route.get('unmet_gate') or route.get('remaining_gate') or route.get('proposed_known_locator_and_gate', '')
            documentary = route.get('mathematical_claim_present') == 'false'
            if documentary:
                if not bibliography:
                    assert route.get('role') == 'documentary source apparatus; no theorem stated', eid
                    assert route.get('proposed_inventory_state') in {
                        'documentary source apparatus; witness-identification gates only',
                        'documentary source apparatus; source/provenance-identification gates only'
                    }, eid
                row['state'] = route['proposed_inventory_state']
                documentary_ids.append(eid)
            else:
                row['state'] = ('substantively routed; proof and literature gates remain' if route['volume'] == 'III.D'
                                else 'transferred after full source-content routing')
            row['check_outcome'] = judgment
            if gate:
                row['check_outcome'] += (' Remaining documentary gate: ' if documentary
                                         else ' Remaining source/publication gate: ') + gate
            row['check_outcome'] += ' This route is not a new proof check; historical checks remain separately recorded.'
        for key in ['recorded_checks', 'your_check', 'credited_to', 'same_as', 'merged_into', 'paper', 'printed_label']:
            assert row[key] == before[key], (eid, key)
        if protected:
            assert row['state'] == before['state'] and row['check_outcome'] == before['check_outcome']
            if bibliography:
                assert row['volume'] == before['volume']
        if row != before:
            changes.append({'eid': eid, 'old_volume': before['volume'], 'new_volume': row['volume'],
                            'old_state': before['state'], 'new_state': row['state'],
                            'publication_or_check_protected': str(protected).lower(), 'routing_record': locator})
    receipt = {'date': datetime.now(timezone.utc).date().isoformat(),
               'recorded_at': datetime.now(timezone.utc).isoformat(),
               'model': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
               'effort': 'not exposed by the runtime', 'routes': len(routes),
               'inventory_rows': len(inventory), 'changed_rows': len(changes),
               'protected_rows': protected_count, 'proof_events_created': 0,
               'same_relations_created': 0, 'historical_checks_promoted': 0,
               'documentary_no_theorem_rows': len(documentary_ids),
               'documentary_ids': documentary_ids,
               'bibliography_apparatus_no_theorem_rows': len(bibliography_apparatus_ids),
               'bibliography_apparatus_ids': bibliography_apparatus_ids,
               'protected_bibliography_rows': len(protected_bibliography_ids),
               'protected_bibliography_volume_state_and_checks_preserved': protected_bibliography_ids,
               'routed_volumes': dict(collections.Counter(item['volume'] for item, _ in routes.values())),
               'input_inventory_sha256': hashlib.sha256(original).hexdigest(), 'inputs': inputs,
               'applied': args.apply}
    if args.apply:
        write(target, fields, inventory)
        receipt['output_inventory_sha256'] = hashlib.sha256(target.read_bytes()).hexdigest()
        if changes:
            serial = 1
            while (AUDIT / f'VOL_III_D_SCHEMES_dossier_overlay_{serial:02d}_receipt.json').exists():
                serial += 1
            write(AUDIT / f'VOL_III_D_SCHEMES_dossier_overlay_{serial:02d}_rows.tsv', list(changes[0]), changes)
            (AUDIT / f'VOL_III_D_SCHEMES_dossier_overlay_{serial:02d}_receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps({key: value for key, value in receipt.items() if key != 'inputs'}, indent=2))

if __name__ == '__main__':
    main()
