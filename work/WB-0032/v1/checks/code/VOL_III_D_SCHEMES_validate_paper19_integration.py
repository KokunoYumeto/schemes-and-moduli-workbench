#!/usr/bin/env python3
"""Independent XIX preflight/postcommit checks; never change central tables."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,io,json,re
from VOL_III_D_SCHEMES_first_paper_records import SCHEMAS,EVENT_FIELDS,CROSS_FIELDS
from VOL_III_D_SCHEMES_refresh_workbench import bib_entries
W=Path(__file__).resolve().parents[2];D=W/'deliverables';O=D/'records/sa23_audit/PAPER19'
P='VOL_III_D_SCHEMES_PAPER19_';STEM='E:VOL_III_D_SCHEMES:'
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--preflight',action='store_true');args=ap.parse_args()
def load(name):return json.loads((O/(P+name)).read_text())
def parse(s):
 rd=csv.DictReader(io.StringIO(s),delimiter='\t');rs=list(rd)
 assert all(None not in r and all(v is not None for v in r.values()) for r in rs)
 return rd.fieldnames,rs
def read(p):return parse(Path(p).read_text())
def rows(p):return read(p)[1]
units=load('prepared_entries.json');identity=rows(O/(P+'identity_map_v3.tsv'));nv=load('native_validation.json');im=load('import_manifest.json');baseline=load('central_input_manifest.json');metadata=load('metadata_manifest.json')
classification=load('index_metadata.json')
allowed={'theorem','proposition','lemma','corollary','computation','counterexample','construction','conjecture','claim'}
canonicalq={r['qid']:r for r in rows(W/'source/RESULTS_LEDGER_20261128/tables/QUESTIONS.tsv')}
canonicalo={r['oid']:r for r in rows(W/'source/RESULTS_LEDGER_20261128/tables/OBJECTS.tsv')}
proposedq={r['qid']:r for r in rows(D/'INDEX_STAGING/QUESTIONS.tsv')+classification['question_rows']}
proposedo={r['oid']:r for r in rows(D/'INDEX_STAGING/OBJECTS.tsv')+classification['object_rows']}
for r in classification['question_rows']:
 assert r==canonicalq[r['qid']]
 assert set(filter(None,r['parent'].split(' ; ')))<=set(proposedq)
 assert set(filter(None,r['objects'].split(' ; ')))<=set(proposedo)
for r in classification['object_rows']:
 if r['oid'] in canonicalo:assert r==canonicalo[r['oid']]
for u in units:
 assert u['index_kind'] in allowed
 assert set(classification['area_qids'])<=set(u['questions'].split(' ; '))<=set(proposedq)
 assert u['objects'] and set(u['objects'].split(' ; '))<=set(proposedo)
 assert 'O:crystalline-cohomology' not in u['objects'].split(' ; ')
 assert (u['index_kind']=='computation')==(u['label']=='example-point')
assert len(units)==22 and len(identity)==12 and nv['status']=='PASS'
events=rows(O/(P+'own_events.tsv'))+rows(O/(P+'import_events.tsv'))
assert len(events)==im['total_events'] and len({r['event_id'] for r in events})==len(events)
newids={u['eid'] for u in units};sourceids={m['source_eid'] for m in identity}
whole={m['source_eid']:m['proposed_whole_same_target'] for m in identity if m['proposed_whole_same_target']}
assert len(newids)==22 and len(whole)==7 and len(sourceids-set(whole))==5
links=load('planned_links.json');assert sum(x['kind']=='same' for x in links)==7
assert not any(x['kind']=='settles' for x in links)
by={u['label']:u for u in units};anchors=[];refs=set()
tags={}
for line in (W/'source/stacks/source/tags/tags').read_text().splitlines():
 if line and not line.startswith('#'):
  tag,label=line.split(',',1);tags[label]=tag
for u in units:
 s=(W/u['staged_file']).read_text();assert H(W/u['staged_file'])==u['unit_sha256']==nv['unit_sha256'][u['label']]
 anchors+=re.findall(r'\\label\{([^}]+)\}',s);refs.update(re.findall(r'\\(?:eqref|ref|autoref|pageref)\{([^}]+)\}',s))
 assert s.count('\\begin{proof}')==1 and s.count('\\end{proof}')==1
assert len(anchors)==len(set(anchors)) and refs<=set(anchors)|set(tags)
for r in events:
 assert r['statement_id'] in newids|sourceids
 assert set(filter(None,r['unit_labels'].split(' ; ')))<=set(by)
for f in im['source_files']:assert H(W/f['path'])==f['sha256']
history=rows(O/(P+'historical_index_checks.tsv'));assert len(history)==10
assert not {'E:OQ1022_Q28:prop-4.2','E:OQ1022_Q28:lem-6.1'}&{r['eid'] for r in history}
if args.preflight:
 for name,b in baseline.items():
  if not name.startswith('_'):assert H(D/name)==b['sha256'],name
 for name,h in baseline['_native_files'].items():assert H(D/name)==h,name
 for name,m in metadata['updates'].items():assert H(D/name)==m['before_sha256'],name
 result=dict(status='PASS',phase='preflight only',source_identities=12,whole_same_links=7,proper_relations=5,new_entries=22,
  native_units=22,actual_current_events=len(events),historical_checks=10,native_refs_closed=True,
  input_guards_match=True,central_mutations=0,source_tex_sha256=units[0]['paper_sha256'],recorded_at=datetime.now(timezone.utc).isoformat())
 (O/(P+'preflight_validation.json')).write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));raise SystemExit(0)

receipt=load('integration_receipt.json');assert receipt['status'].startswith('COMMITTED')
for name,h in receipt['output_sha256'].items():assert H(D/name)==h,name
base=json.loads((W/'work/unit_checks/paper19/preintegration_baseline.json').read_text())
tables={}
for name,schema in SCHEMAS.items():
 head,rr=read(D/'INDEX_STAGING'/name);assert head==schema.split(),name;tables[name]=rr
for name,fields in [('CHECK_EVENTS.tsv',EVENT_FIELDS),('CROSSWALK.tsv',CROSS_FIELDS)]:assert read(D/name)[0]==fields
entries={r['eid']:r for r in tables['ENTRIES.tsv']};assert len(entries)==len(tables['ENTRIES.tsv'])
assert newids|sourceids<=set(entries)
questions={r['qid'] for r in tables['QUESTIONS.tsv']};assert 'Q:oq-q28' in questions
objects={r['oid'] for r in tables['OBJECTS.tsv']}
for eid in newids|sourceids:
 assert set(classification['area_qids'])<=set(entries[eid]['questions'].split(' ; '))<=questions
 assert entries[eid]['objects'] and set(entries[eid]['objects'].split(' ; '))<=objects
 assert entries[eid]['kind'] in allowed
 if eid in newids:assert entries[eid]['provenance'].startswith('ours:')
assert entries[STEM+'example-point']['kind']=='computation'
for name,key in [('QUESTIONS.tsv','qid'),('OBJECTS.tsv','oid')]:
 oldrows=parse(base['INDEX_STAGING/'+name]['content'])[1];newmap={r[key]:r for r in tables[name]}
 for r in oldrows:assert newmap[r[key]]==r
 for r in classification['question_rows' if key=='qid' else 'object_rows']:assert newmap[r[key]]==r
current=rows(D/'CHECK_EVENTS.tsv');cur={r['event_id']:r for r in current};assert len(cur)==len(current)
oldcur=parse(base['CHECK_EVENTS.tsv']['content'])[1]
for r in oldcur:assert cur[r['event_id']]==r
for r in events:assert cur[r['event_id']]=={k:r[k] for k in EVENT_FIELDS}
assert len(current)==len(oldcur)+len(events)
checks=tables['CHECKS.tsv'];checkkey=lambda r:tuple(r[k] for k in ['eid','date','who','type','scope'])
assert len({checkkey(r) for r in checks})==len(checks)
oldchecks=parse(base['INDEX_STAGING/CHECKS.tsv']['content'])[1]
oldcheckmap={checkkey(r):r for r in oldchecks};checkmap={checkkey(r):r for r in checks}
for k,r in oldcheckmap.items():assert checkmap[k]==r
for r in history:assert checkmap[checkkey(r)]==r
assert len(checks)==len(oldchecks)+len(events)+10
inv={r['item_id']:r for r in rows(D/'VOL_III_D_SCHEMES_inventory.tsv')};oldinv={r['item_id']:r for r in parse(base['VOL_III_D_SCHEMES_inventory.tsv']['content'])[1]}
assert len(inv)==7920 and len(oldinv)==7898 and set(inv)-set(oldinv)==newids
for eid,old in oldinv.items():
 if eid not in sourceids:assert inv[eid]==old
 else:
  for k in ['volume','recorded_checks','credited_to','source_run','source_file','kind']:assert inv[eid][k]==old[k]
  for k in ['paper','printed_label','your_check','same_as','merged_into']:
   assert all(x in inv[eid][k].split(' ; ') for x in old[k].split(' ; ') if x and x!='none yet')
  if eid not in whole:assert inv[eid]['same_as']==old['same_as'] and inv[eid]['merged_into']==old['merged_into']
linkkey=lambda r:(r['a'],r['kind'],r['b'])
oldlinks=parse(base['INDEX_STAGING/LINKS.tsv']['content'])[1];lm={linkkey(r):r for r in tables['LINKS.tsv']}
assert len(lm)==len(tables['LINKS.tsv'])
for r in oldlinks:assert lm[linkkey(r)]==r
for r in links:
 assert r['a'] in entries and r['b'] in entries
 assert lm[linkkey(r)]['map']==r['map']
newlinks=[r for r in tables['LINKS.tsv'] if linkkey(r) not in {linkkey(x) for x in oldlinks}]
assert len(newlinks)==len(links) and sum(r['kind']=='same' for r in newlinks)==7
cross={r['eid']:r for r in rows(D/'CROSSWALK.tsv')};assert len(cross)==272
homes=rows(D/'VOL_III_D_SCHEMES_STACKS_HOMES.tsv');assert len(homes)==410
newhomes=[r for r in homes if r['eid'] in newids];assert len(newhomes)==22
for r in newhomes:assert r['relation']=='none' and all(not r[k] for k in ['target_origin','target_tag','target_label','source_file','source_lines'])
recordbytes=(D/'stacks_units/RECORDS.jsonl').read_text();assert recordbytes.startswith(base['stacks_units/RECORDS.jsonl']['content'])
records=[json.loads(x) for x in recordbytes.splitlines()];assert len(records)==210
recordmap={r['label']:r for r in records};assert len(recordmap)==210
for name,h in base['_native_files'].items():
 if name!='stacks_units/RECORDS.jsonl':assert H(D/name)==h
for u in units:
 r=recordmap[u['native_label']];same=[e for e,t in whole.items() if t==u['label']]
 assert r['renders']==u['eid'] and r['paper_label']==u['label'] and r['index_eid']==same and r['same_as']==''
 assert r['kind']==u['native_kind'] and r['licence']=='CC0-1.0' and r['status']=='checked'
 assert r['unit_file']==u['unit_file']==cross[u['eid']]['unit_file'] and H(D/u['unit_file'])==u['unit_sha256']
 assert all(c in cur for c in r['checks'])
 for x in r['uses']:
  if x.startswith('stacks:'):assert x[7:] in set(tags.values())
  elif x.startswith('unit:'):assert x[5:] in recordmap
  else:assert x.startswith('bib:')
assert len(rows(D/'STACKS_ERRATA.tsv'))==25
for name,m in metadata['updates'].items():assert H(D/name)==m['after_sha256']
oldbib=bib_entries(base['VOL_III_D_SCHEMES_references.bib']['content']);newbib=bib_entries((D/'VOL_III_D_SCHEMES_references.bib').read_text());bm={r['citation_key']:r for r in newbib}
assert len(bm)==len(newbib)==len(oldbib)+7
for r in oldbib:
 z=bm[r['citation_key']]
 if r['citation_key']=='Illusie1972VI':assert {**r,'title':'Cohomologie de diagrammes'}==z and z['verification']=='unverified'
 else:assert z==r
result=dict(status='PASS',phase='postcommit',recorded_at=datetime.now(timezone.utc).isoformat(),
 outputs_verified=len(receipt['output_sha256']),printed_units_added=22,native_units_total=210,
 inventory_rows=7920,inventory_sha256=H(D/'VOL_III_D_SCHEMES_inventory.tsv'),current_events_total=len(current),current_events_added=len(events),
 crosswalk_total=272,homes_total=410,errata_total=25,whole_same_links_added=7,historical_events_added=10,historical_promotions=0,
 prior_native_bytes_preserved=True,prior_inventory_proof_fields_preserved=True,headers_exact=True,
 references_closed=True,existing_master_changed_fields={'Illusie1972VI':['title']},completed_paper18_unchanged=True,
 required_subject_areas_present=True,new_question_parent_object_references_closed=True,
 canonical_question_rows_added=len(classification['question_rows']),object_rows_added=len(classification['object_rows']),
 new_index_provenance_prefix='ours:',paper_example_preserved_with_index_kind_computation=True,
 prior_area_object_kind_metadata_unmodified=True,
 mathematical_computation=False,central_mutations=0,receipt_sha256=H(O/(P+'integration_receipt.json')))
(O/(P+'postintegration_validation.json')).write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
