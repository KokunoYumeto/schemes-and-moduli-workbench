"""Scope reconciliation and consistency checks for the approved sixth manuscript."""
from pathlib import Path
import csv,json,hashlib,re,shutil
W=Path(__file__).resolve().parents[1];P=W/'papers/06_weak_lefschetz';v=W/'workbench/work/WB-0003/v2';stem='VOL_III_B_CRYSTALS_06_weak_lefschetz'
def read(p):
 with p.open() as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(p,fields,rows):
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
def join(a,b):return ' ; '.join(dict.fromkeys(x.strip() for x in (a+' ; '+b).split(' ; ') if x.strip()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
f,inv=read(W/'VOL_III_B_CRYSTALS_inventory.tsv');ix={x['item_id']:x for x in inv};ef,ev=read(W/'CHECK_EVENTS.tsv');ev=[x for x in ev if not x['event_id'].startswith('C06-SCOPE-')]
mp=W/'audits/crystalline/VOL_III_B_CRYSTALS_A_family_paper06_mapping.tsv';_,mapping=read(mp)
for n,a in enumerate(mapping,1):
 if a['fully_represented']=='yes':continue
 r=ix[a['item_id']];r['notes']=join(r['notes'],a['relation']+' '+a['remaining_scope']);r['state']='statement scope mapped; original proof gate pending'
 if 'unit-root' in a['relation'] or 'operator-duality' in a['relation'] or 'torsion-duality' in a['relation']:r['paper']='Stable Frobenius and torsion duality (separate pending paper)'
 elif 'specialization' in a['relation'] or 'BMS-phenomenon' in a['relation']:r['paper']='Generic-special crystalline torsion (separate pending treatment)'
 elif 'cyclic' in a['item_id'] or 'coherent-restriction-false' in a['item_id']:r['paper']='Cyclic-cover coherent counterexamples (scope comparison pending)'
 else:r['paper']='Classical DVR background; exact abstract scope preserved'
 cid=f'C06-SCOPE-{n:02}';r['your_check']=join(r['your_check'],cid)
 ev.append(dict(event_id=cid,statement_id=a['item_id'],date='2026-11-30',who='GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026, crystalline statement comparison and root record review',type='carried as background without fault found',scope='Original statement compared against paper06; coverage only, not a new full-proof certification. '+a['relation'],outcome='Distinct scope preserved. '+a['remaining_scope'],evidence=mp.relative_to(W).as_posix()))
ix['N:VOL_III_B_CRYSTALS:cor-wl-positive-comparisons']['same_as']='E:RESEARCH_SA15:thm:A-all-degree-ranges'
write(W/'VOL_III_B_CRYSTALS_inventory.tsv',f,inv);write(W/'CHECK_EVENTS.tsv',ef,ev)
write(v/'CHECK_EVENTS.tsv',ef,[x for x in ev if x['event_id'].startswith('C06-')]);shutil.copy2(mp,v/'checks'/mp.name)
lit=(W/'LITERATURE.md').read_text();lit=lit[lit.index('## 2026-11-30 — Sixth paper:'):];(v/'LITERATURE.md').write_text(lit)
(v/'MANIFEST.sha256').write_text(''.join(sha(p)+'  '+p.relative_to(v).as_posix()+'\n' for p in sorted(v.rglob('*')) if p.is_file() and p.name!='MANIFEST.sha256'))
_,cross=read(W/'CROSSWALK.tsv');ids={x['event_id']:x for x in ev};assert len(ids)==len(ev);assert len(ix)==len(inv)
ours=[x for x in cross if x['paper']=='06_weak_lefschetz'];assert len(ours)==24
for a in ours:
 for e in a['ledger_ids'].split(' ; '):assert e in ix,(a,e)
 for c in a['check'].split(' ; '):assert c in ids,(a,c)
a=json.loads((W/'audits/root/VOL_III_B_CRYSTALS_weak_lefschetz_final_approval.json').read_text());assert sha(P/(stem+'.tex'))==a['tex_sha256'];assert sha(P/(stem+'.pdf'))==a['pdf_sha256']
for line in (v/'MANIFEST.sha256').read_text().splitlines():
 h,p=line.split('  ',1);assert sha(v/p)==h,p
assert sha(v/(stem+'.tex'))==a['tex_sha256'] and sha(v/(stem+'.pdf'))==a['pdf_sha256']
_,tags=read(v/'PERMANENT_TAGS.tsv');assert {x['tag'] for x in tags}=={f'WB-0003.{i:03}' for i in range(1,5)}
_,src=read(P/'VOL_III_B_CRYSTALS_06_SOURCES.tsv');assert len({x['key'] for x in src})==16
r={'status':'PASS','paper':'06_weak_lefschetz','formal_statements':24,'current_check_events':len([x for x in ev if x['event_id'].startswith('C06-')]),'fully_represented_A_family_ids':[x['item_id'] for x in mapping if x['fully_represented']=='yes'],'remaining_A_family_scopes':13,'permanent_tags_preserved':4,'verified_bibliography_entries':16,'workbench_manifest':'PASS','crosswalk_event_and_inventory_links':'PASS','source_and_pdf_approval_hashes':'PASS','inventory_rows':len(inv),'events':len(ev),'crosswalk_rows':len(cross)}
(W/'audits/root/VOL_III_B_CRYSTALS_weak_lefschetz_records_validation.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
