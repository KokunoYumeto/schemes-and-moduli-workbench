#!/usr/bin/env python3
"""Materialize actual XX activities; the 34 source-era checks stay INDEX-only."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,json,re
from VOL_III_D_SCHEMES_first_paper_records import EVENT_FIELDS
W=Path(__file__).resolve().parents[2];D=W/'deliverables';O=D/'records/sa23_audit/PAPER20'
P='VOL_III_D_SCHEMES_PAPER20_';STEM='E:VOL_III_D_SCHEMES:'
R=D/'records/paper20_root';N=D/'records/quotient_blind/PAPER20_NATIVE'
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--extra-events',action='append',default=[]);args=ap.parse_args()
def rows(p):
 with Path(p).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(n,x):(O/(P+n)).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
units=json.loads((O/(P+'prepared_entries.json')).read_text());labels=[u['label'] for u in units]
sourceids={r['eid'] for r in rows(O/(P+'identity_map_effective.tsv'))};newids={u['eid'] for u in units}
sources={};normal=[];unresolved=set();external=[]
def bind(p):
 p=Path(p);p=p if p.is_absolute() else W/p
 assert p.is_file(),p;sources[str(p.relative_to(W))]=H(p);return p
def locators(s):
 for x in s.split(' ; '):
  x=re.sub(r':\d+(?:[-–]\d+)?$','',x.split('#',1)[0].strip())
  p=D/x
  if p.is_file():bind(p)
  elif (W/x).is_file():bind(W/x)
  else:unresolved.add(x)
def emit(event_id,eid,who,typ,scope,outcome,record_at,ls,date='2026-11-30'):
 assert eid in sourceids|newids and set(ls)<=set(labels)
 assert typ in {'targeted-proof-check','independent-re-proof','computation-or-formal-certificate','used-and-rechecked','carried-without-fault','refuted','other'}
 external.append(dict(event_id=event_id,statement_id=eid,date=date,who=who,type=typ,scope=scope,outcome=outcome,record_at=record_at,unit_labels=' ; '.join(ls)))
 locators(record_at)
own=rows(bind(O/(P+'own_events.tsv')));assert len(own)==32
for r in own:locators(r['record_at'])
# These eight existing same-session events retain their original closure and
# first-exposure times. Their new TSV serialization is not eight new checks.
tables=[N/'VOL_III_D_SCHEMES_20_prior_main_check_events.tsv',R/'VOL_III_D_SCHEMES_20_native_root_events.tsv']+[Path(x) if Path(x).is_absolute() else W/x for x in args.extra_events]
for table in tables:
 p=bind(table)
 data=rows(p)
 generic={'event_id','occurred_at_utc','event_type','scope','result','evidence','worker','proof_status_effect'}
 if data and set(data[0])==generic:
  rp=bind(p.with_name(p.stem+'_receipt.json'));receipt=json.loads(rp.read_text())
  assert receipt['table_sha256']==H(p) and receipt['rows']==len(data)
  for f in receipt['inputs']:assert H(bind(D/f['path']))==f['sha256']
 for i,r in enumerate(data,2):
  if set(r)==generic:
   assert r['proof_status_effect']=='none; integration metadata only'
   scope='Actual '+r['event_type']+' at '+r['occurred_at_utc']+'. '+r['scope']+' Proof-status effect: '+r['proof_status_effect']+'. Single INDEX anchor only; no per-unit mathematical check association.'
   emit(r['event_id'],STEM+labels[0],r['worker'],'other',scope,r['result'],r['evidence']+' ; '+str(p.relative_to(D))+':'+str(i),[],r['occurred_at_utc'][:10])
   normal.append(dict(source=str(p.relative_to(W)),logical_row=i,event_id=r['event_id'],original_row_sha256=hashlib.sha256(json.dumps(r,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest(),original_statement_id='No statement field: generic assembly activity',normalized_statement_id=STEM+labels[0],transformation='Original ID, time, event type, scope, result, evidence, worker and no-proof-status effect retained; allowed type other; one INDEX anchor and zero unit associations.'))
   continue
  original=dict(r);targets=[x for x in r['statement_id'].split(' ; ') if x]
  recognized=[x for x in targets if x in newids|sourceids]
  eid=recognized[0] if recognized else STEM+labels[0]
  ls=[x.removeprefix(STEM) for x in recognized if x in newids]
  if not recognized:assert r['type']=='other',r
  scope=r['scope']
  if eid!=r['statement_id']:scope+=' [Single INDEX anchor; original target field: '+r['statement_id']+'. This activity is not multiplied into per-unit checks.]'
  emit(r['event_id'],eid,r['who'],r['type'],scope,r['outcome'],r['record_at'],ls,r['date'])
  normal.append(dict(source=str(p.relative_to(W)),logical_row=i,event_id=r['event_id'],original_row_sha256=hashlib.sha256(json.dumps(original,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest(),original_statement_id=r['statement_id'],normalized_statement_id=eid,transformation='Original eight fields unchanged; exact unit association added.' if eid==r['statement_id'] else 'Single anchor; complete original multi-unit scope preserved.'))
p=bind(R/'VOL_III_D_SCHEMES_20_root_targeted_review.json');root=json.loads(p.read_text())
assert len(root['formal_units_checked'])==12
for i,(u,check) in enumerate(zip(units,root['formal_units_checked']),1):
 emit(f'CE-VOL-III-D-20-paper-{i:02d}-root',u['eid'],root['reader'],'targeted-proof-check',
  'Actual complete printed-unit/proof review at V2 '+root['paper_tex_sha256']+'. '+check['scope_and_verdict'],
  'Accepted at the exact stated scope; source-aware proof check, not an independent reconstruction.',str(p.relative_to(D)),[u['label']])
# One actual exact finite execution, not the old shared source certificate.
cp=bind(D/root['finite_computation']['execution_record']);c=json.loads(cp.read_text())
program=bind(D/'checks/code/VOL_III_D_SCHEMES_20_finite_hopf_check.py')
assert H(cp)==root['finite_computation']['record_sha256'] and H(program)==c['program_sha256']==root['finite_computation']['program_sha256']
emit('CE-VOL-III-D-20-finite-root',STEM+'example-nonflat-finite-subgroup',root['reader'],'computation-or-formal-certificate',root['finite_computation']['scope']+' Original execution time '+c['executed_at']+'. Imported without rerun.','PASS: bounded exact finite Hopf/trivial-torsor checks only; no general theorem verified by enumeration.',str(cp.relative_to(D))+' ; '+str(program.relative_to(D)),['example-nonflat-finite-subgroup'])
# Preserve both actual root visual/whole-PDF readings; no per-page multiplication.
for v in ['v1','v2']:
 p=bind(R/f'VOL_III_D_SCHEMES_20_{v}_visual_read.json');r=json.loads(p.read_text())
 assert len(r['pages'])==11 and r['actual_scope']
 emit('CE-VOL-III-D-20-pages-'+v+'-root',STEM+labels[0],r['reader'],'other',r['actual_scope']+' PDF SHA256 '+r['pdf_sha256']+'; completed '+r['read_completed_utc']+'. Single whole-PDF reading, not eleven independent proof checks.',r.get('verdict',r['candidate']),str(p.relative_to(D)),labels)
# Newcomer reading records explicitly distinguish PDF text from actual images.
C=D/'records/inventory_work/PAPER20_NEWCOMER'
for v in ['V1','V2']:
 p=bind(C/f'VOL_III_D_SCHEMES_20_NEWCOMER_{v}_RECEIPT.json');r=json.loads(p.read_text())
 assert r['whole_pdf_text_read'] and r['pdf_pages']==11
 visual=r.get('visual_pages_actually_displayed_and_read',r.get('v2_visual_pages',[]))
 scope=f'Complete {v} eleven-page PDF-text newcomer reading, including all five printed references. Actual image review is confined to pages '+(','.join(map(str,visual)) if visual else 'none')+'. Exposition/notation/hypothesis presentation only; no independent proof, raw bibliography or external-source verification claimed.'
 outcome=r.get('decision','Five first-use/expository recommendations, no substantive blocker; exact findings preserved in the V1 record.')
 review=C/f'VOL_III_D_SCHEMES_20_NEWCOMER_{v}_REVIEW.md';bind(review)
 emit('CE-VOL-III-D-20-newcomer-'+v.lower(),STEM+labels[0],r['worker_disclosure']+'; /root/inventory','other',scope,outcome,str(p.relative_to(D))+' ; '+str(review.relative_to(D)),labels)
for p in [N/'VOL_III_D_SCHEMES_20_prior_main_check_events_receipt.json',N/'VOL_III_D_SCHEMES_20_native_seal.json',N/'VOL_III_D_SCHEMES_20_native_SHA256SUMS.txt',R/'VOL_III_D_SCHEMES_20_native_root_read.json',R/'VOL_III_D_SCHEMES_20_native_stage_admission.json',R/'VOL_III_D_SCHEMES_20_root_review_admission.json',R/'VOL_III_D_SCHEMES_20_mapping_root_admission.json',R/'VOL_III_D_SCHEMES_20_mapping_root_successor.json',R/'VOL_III_D_SCHEMES_20_root_literature.md',O/(P+'rigidity_metadata_addendum.json'),O/(P+'native_validation.json')]:bind(p)
all_events=own+external
assert len({r['event_id'] for r in all_events})==len(all_events)
assert not {r['event_id'] for r in all_events}&{r['event_id'] for r in rows(D/'CHECK_EVENTS.tsv')}
assert sum(r['type']=='independent-re-proof' for r in all_events)==4
assert sum(r['type']=='computation-or-formal-certificate' for r in all_events)==1
with (O/(P+'import_events.tsv')).open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=EVENT_FIELDS+['unit_labels'],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(external)
save('event_normalization.json',dict(original_external_TSV_rows=len(normal),event_splits=0,rows=normal,historical_source_promotions=0,prior_same_session_main_rows=8,new_checks_from_materialization=0,blind_original_body_read_by_mapper=False,hashing_is_not_proof_exposure=True))
manifest=dict(status='READY: actual recorded events only',recorded_at=datetime.now(timezone.utc).isoformat(),paper_sha256=units[0]['paper_sha256'],own_events=len(own),external_events=len(external),total_events=len(all_events),types={t:sum(r['type']==t for r in all_events) for t in sorted({r['type'] for r in all_events})},historical_index_associations_separate=34,historical_events_in_current_CHECK_EVENTS=0,original_statement_only_main_reproofs=4,shared_original_source_computation_current_runs=0,current_finite_executions=1,mapper_reruns=0,source_files=[dict(path=k,sha256=v) for k,v in sorted(sources.items())],unresolved_record_locators=sorted(unresolved),own_table_sha256=H(O/(P+'own_events.tsv')),external_table_sha256=H(O/(P+'import_events.tsv')),normalization_receipt_sha256=H(O/(P+'event_normalization.json')),central_mutations=0)
save('import_manifest.json',manifest)
print(json.dumps({k:v for k,v in manifest.items() if k not in ['source_files','unresolved_record_locators']},indent=2))
