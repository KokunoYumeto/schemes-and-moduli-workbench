"""Verify the prepared first paper09 filing against its approval and exact hashes."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

W=Path(__file__).resolve().parents[1]
V=W/'workbench/work/pending-weak-formal/v1'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
a=json.loads((W/'audits/root/VOL_III_B_CRYSTALS_weak_formal_final_approval.json').read_text())
inventory=rows(W/'VOL_III_B_CRYSTALS_inventory.tsv')
events=rows(W/'CHECK_EVENTS.tsv')
cross=rows(W/'CROSSWALK.tsv')
assert len(inventory)==3553
assert len({x['item_id'] for x in inventory})==len(inventory)
assert len({x['event_id'] for x in events})==len(events)
finalevents=[x for x in events if x['event_id'].startswith('C09-FINAL-')]
assert len(finalevents)==90
printed=[x for x in cross if x['paper']=='09_weak_formal']
assert len(printed)==52 and len({x['paper_label'] for x in printed})==52
for r in cross:
    assert all(x.strip().startswith('E:') for x in r['ledger_ids'].split(' ; ') if x.strip()),r
statements=rows(V/'STATEMENTS.tsv')
assert len(statements)==52
for r in statements:
    assert all(x.strip().startswith('E:') for x in r['ledger_ids'].split(' ; ') if x.strip()),r
    assert all(x.strip().startswith('N:') for x in r['local_item_ids'].split(' ; ') if x.strip()),r
indexed=rows(V/'EVIDENCE_INDEX.tsv')
for r in indexed:
    assert sha(V/r['workbench_record'])==r['sha256'],r
manifest=(V/'MANIFEST.sha256').read_text().splitlines()
for line in manifest:
    digest,name=line.split('  ',1)
    assert sha(V/name)==digest,name
assert {str(p.relative_to(V)) for p in V.rglob('*') if p.is_file() and p.name!='MANIFEST.sha256'}=={line.split('  ',1)[1] for line in manifest}
stem='VOL_III_B_CRYSTALS_09_weak_formal'
assert sha(V/(stem+'.tex'))==a['tex_sha256']
assert sha(V/(stem+'.pdf'))==a['pdf_sha256']
source=(W/'papers/09_weak_formal/SOURCES.md')
assert sha(V/'SOURCES.md')==sha(source)
forbidden=['E:POLISH_CRISTAUX:DE-inf','E:POLISH_CRISTAUX:DE-intrinsic-nerve','E:POLISH_CRISTAUX:DE-R10']
for item in inventory:
    if item['item_id'] in forbidden:assert item['state']!='printed-checked'
out=W/'audits/root/VOL_III_B_CRYSTALS_weak_formal_final_filing_verification.json'
assert not out.exists()
record=dict(verified_utc=datetime.now(timezone.utc).isoformat(),inventory_rows=len(inventory),paper09_formal_statements=len(printed),final_prefix_events=len(finalevents),workbench_evidence_records=len(indexed),workbench_manifest_entries=len(manifest),tex_sha256=a['tex_sha256'],pdf_sha256=a['pdf_sha256'],source_register_sha256=sha(source),all_exact_manifest_hashes_pass=True,all_evidence_index_hashes_pass=True,inherited_and_local_id_columns_pass=True,global_ids_unique=True,status='Paper09 first filing verified; ready to select the next closest-to-finished paper')
out.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
