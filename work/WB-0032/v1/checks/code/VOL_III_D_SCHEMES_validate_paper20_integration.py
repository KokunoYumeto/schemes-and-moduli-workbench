#!/usr/bin/env python3
"""Independent XX preflight/postcommit integrity validator; no central writes."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,io,json,re
from VOL_III_D_SCHEMES_first_paper_records import SCHEMAS,EVENT_FIELDS,CROSS_FIELDS
from VOL_III_D_SCHEMES_refresh_workbench import bib_entries
W=Path(__file__).resolve().parents[2];D=W/'deliverables';O=D/'records/sa23_audit/PAPER20'
P='VOL_III_D_SCHEMES_PAPER20_';STEM='E:VOL_III_D_SCHEMES:'
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--preflight',action='store_true');args=ap.parse_args()
def load(n):return json.loads((O/(P+n)).read_text())
def parse(s):
 rd=csv.DictReader(io.StringIO(s),delimiter='\t');rs=list(rd)
 assert all(None not in r and all(v is not None for v in r.values()) for r in rs)
 return rd.fieldnames,rs
def read(p):return parse(Path(p).read_text())
def rows(p):return read(p)[1]
units=load('prepared_entries.json');identity=rows(O/(P+'identity_map_effective.tsv'));nv=load('native_validation.json');im=load('import_manifest.json')
baseline=load('central_input_manifest.json');metadata=load('metadata_manifest.json');classification=load('index_metadata.json');addendum=load('rigidity_metadata_addendum.json')
source=load('source_index_entries.json');newids={u['eid'] for u in units};sourceids={m['eid'] for m in identity}
whole={m['eid']:m['same_target'] for m in identity if m['same_target']}
assert len(units)==12 and len(identity)==19 and whole=={'E:RESEARCH_SA23:geo-Kd':'corollary-free-general-linear'}
assert nv['status']=='PASS' and nv['unit_count']==12
events=rows(O/(P+'own_events.tsv'))+rows(O/(P+'import_events.tsv'));assert len(events)==im['total_events']
assert len({r['event_id'] for r in events})==len(events)
assert sum(r['type']=='independent-re-proof' for r in events)==4 and sum(r['type']=='computation-or-formal-certificate' for r in events)==1
for f in im['source_files']:assert H(W/f['path'])==f['sha256'],f['path']
canonicalq={r['qid']:r for r in rows(W/'source/RESULTS_LEDGER_20261128/tables/QUESTIONS.tsv')}
canonicalo={r['oid']:r for r in rows(W/'source/RESULTS_LEDGER_20261128/tables/OBJECTS.tsv')}
qmap={r['qid']:r for r in rows(D/'INDEX_STAGING/QUESTIONS.tsv')+classification['question_rows']}
omap={r['oid']:r for r in rows(D/'INDEX_STAGING/OBJECTS.tsv')+classification['object_rows']}
assert len(classification['question_rows'])==len(classification['object_rows'])==5
for r in classification['question_rows']:
 assert r==canonicalq[r['qid']]
 assert set(filter(None,r['parent'].split(' ; ')))<=set(qmap)
 assert set(filter(None,r['objects'].split(' ; ')))<=set(omap)
for r in classification['object_rows']:assert r==canonicalo[r['oid']]
allowed={'theorem','proposition','lemma','corollary','computation','counterexample','construction','conjecture','claim'}
for u in units:
 assert u['index_kind'] in allowed and set(classification['area_qids'])<=set(u['questions'].split(' ; '))<=set(qmap)
 assert u['objects'] and set(u['objects'].split(' ; '))<=set(omap) and 'O:crystalline-cohomology' not in u['objects'].split(' ; ')
 assert u['provenance'].startswith('ours:')
 if u['kind']=='example':assert u['index_kind']=='counterexample' and u['native_kind']=='example'
delta=addendum['unit_field_overrides']['credit'];u=next(x for x in units if x['label']==addendum['target_label'])
assert u['credit']==delta['new'] and delta['new'] in u['provenance'] and delta['old'] not in u['provenance']
tags={}
for line in (W/'source/stacks/source/tags/tags').read_text().splitlines():
 if line and not line.startswith('#'):
  tag,label=line.split(',',1);tags[label]=tag
anchors=[];refs=set();by={u['label']:u for u in units};native={u['native_label']:u for u in units}
for u in units:
 p=W/u['staged_file'];s=p.read_text();assert H(p)==u['unit_sha256']==nv['unit_sha256'][u['label']]
 assert p.stat().st_mode&0o777==0o444
 assert s.count('\\begin{proof}')==s.count('\\end{proof}')==1
 anchors+=re.findall(r'\\label\{([^}]+)\}',s);refs.update(re.findall(r'\\(?:ref|eqref|autoref|pageref)\{([^}]+)\}',s))
assert len(anchors)==len(set(anchors))==12 and refs<=set(anchors)|set(tags)
pos={n:i for i,n in enumerate(nv['unit_order'])}
for u in units:
 for dep in u['native_dependencies']:assert dep in native and pos[dep]<pos[u['native_label']]
for r in events:
 assert r['statement_id'] in newids|sourceids
 assert set(filter(None,r['unit_labels'].split(' ; ')))<=set(by)
links=load('planned_links.json');assert len(links)==18 and sum(r['kind']=='same' for r in links)==1
assert sum(r['kind']=='sharpens' for r in links)==2 and not any(r['kind']=='settles' for r in links)
assert next(r for r in links if r['b']=='E:RESEARCH_SA23:geo-Ka')['map']==addendum['qualified_sharpens_map']
history=rows(O/(P+'historical_index_checks.tsv'));assert len(history)==34
assert load('historical_collision_receipt.json')['events_to_add_to_current_CHECK_EVENTS']==0
for n,h in metadata['individual_paper_files'].items():assert H(D/n)==h,n
if metadata['upstream_build']:
 a=metadata['upstream_build'];assert H(D/a['path'])==a['sha256']
 b=json.loads((D/a['path']).read_text());assert b['make_exit_code']==0 and b['pdf_exists']
 assert isinstance(a['pages'],int) and a['pages']>0 and b['pages']==a['pages']
 assert b['completed_auxiliary_targets']==b['expected_auxiliary_targets']==118
 assert not b['undefined_references_or_citations'] and not b['overfull_pt'] and not b['multiply_defined_label_warnings']
if args.preflight:
 for n,b in baseline.items():
  if not n.startswith('_'):assert H(D/n)==b['sha256'],n
 for n,h in baseline['_native_files'].items():assert H(D/n)==h,n
 for n,m in metadata['updates'].items():assert H(D/n)==m['before_sha256'],n
 result=dict(status='PASS',phase='preflight only',source_identities=19,whole_same_links=1,proper_or_strengthened_relations=18,new_entries=12,native_units=12,actual_current_events=len(events),historical_INDEX_only_associations=34,native_refs_closed=True,three_native_proof_edges_acyclic=True,input_guards_match=True,central_mutations=0,source_tex_sha256=units[0]['paper_sha256'],recorded_at=datetime.now(timezone.utc).isoformat())
 (O/(P+'preflight_validation.json')).write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));raise SystemExit(0)

receipt=load('integration_receipt.json');assert receipt['status'].startswith('COMMITTED')
for n,h in receipt['output_sha256'].items():assert H(D/n)==h,n
base=json.loads((W/'work/unit_checks/paper20/preintegration_baseline.json').read_text())
tables={}
for n,schema in SCHEMAS.items():
 head,rs=read(D/'INDEX_STAGING'/n);assert head==schema.split();tables[n]=rs
for n,fields in [('CHECK_EVENTS.tsv',EVENT_FIELDS),('CROSSWALK.tsv',CROSS_FIELDS)]:assert read(D/n)[0]==fields
entries={r['eid']:r for r in tables['ENTRIES.tsv']};assert len(entries)==len(tables['ENTRIES.tsv'])==837
assert newids|sourceids<=set(entries)
for r in parse(base['INDEX_STAGING/ENTRIES.tsv']['content'])[1]:assert entries[r['eid']]==r
for eid in newids|sourceids:
 r=entries[eid];assert r['kind'] in allowed and set(classification['area_qids'])<=set(r['questions'].split(' ; '))<=set(qmap)
 assert r['objects'] and set(r['objects'].split(' ; '))<=set(omap)
 if eid in newids:assert r['provenance']==by[eid.removeprefix(STEM)]['provenance']
for r in source:
 z=entries[r['eid']]
 for k in ['kind','provenance','recorded_by','date','run_ids','questions','objects']:assert z[k]==r[k]
 if r['eid'] not in whole:assert z==r
 else:assert z['statement_at']==by[whole[r['eid']]]['statement_at'] and r['statement_at'] in z['also_at']
for n,key in [('QUESTIONS.tsv','qid'),('OBJECTS.tsv','oid')]:
 new={r[key]:r for r in tables[n]}
 for r in parse(base['INDEX_STAGING/'+n]['content'])[1]:assert new[r[key]]==r
 for r in classification['question_rows' if key=='qid' else 'object_rows']:assert new[r[key]]==r
current=rows(D/'CHECK_EVENTS.tsv');cur={r['event_id']:r for r in current};assert len(cur)==len(current)
oldcur=parse(base['CHECK_EVENTS.tsv']['content'])[1]
for r in oldcur:assert cur[r['event_id']]==r
for r in events:assert cur[r['event_id']]=={k:r[k] for k in EVENT_FIELDS}
assert len(current)==len(oldcur)+len(events)
ck=lambda r:tuple(r[k] for k in ['eid','date','who','type','scope'])
checks={ck(r):r for r in tables['CHECKS.tsv']};assert len(checks)==len(tables['CHECKS.tsv'])
oldchecks=parse(base['INDEX_STAGING/CHECKS.tsv']['content'])[1]
for r in oldchecks+history:assert checks[ck(r)]==r
assert len(checks)==len(oldchecks)+len(events)+34
inv={r['item_id']:r for r in rows(D/'VOL_III_D_SCHEMES_inventory.tsv')};oldinv={r['item_id']:r for r in parse(base['VOL_III_D_SCHEMES_inventory.tsv']['content'])[1]}
assert len(inv)==7932 and len(oldinv)==7920 and set(inv)-set(oldinv)==newids
for eid,old in oldinv.items():
 if eid not in sourceids:assert inv[eid]==old
 else:
  for k in ['recorded_checks','credited_to','source_run','source_file','kind']:assert inv[eid][k]==old[k]
  if eid=='E:DOSSIER_EGA_SGA:MP-SA23-060':assert inv[eid]['volume']=='III.D' and 'III.C' in inv[eid]['notes']
  else:assert inv[eid]['volume']==old['volume']
  for k in ['paper','printed_label','your_check','same_as','merged_into']:
   assert all(x in inv[eid][k].split(' ; ') for x in old[k].split(' ; ') if x and x!='none yet')
  if eid not in whole:assert inv[eid]['same_as']==old['same_as'] and inv[eid]['merged_into']==old['merged_into']
lk=lambda r:(r['a'],r['kind'],r['b']);lm={lk(r):r for r in tables['LINKS.tsv']};assert len(lm)==len(tables['LINKS.tsv'])==675
for r in parse(base['INDEX_STAGING/LINKS.tsv']['content'])[1]:assert lm[lk(r)]==r
for r in links:
 assert r['a'] in entries and r['b'] in set(entries)|set(qmap)
 assert lm[lk(r)]['map']==r['map']
cross={r['eid']:r for r in rows(D/'CROSSWALK.tsv')};assert len(cross)==284
for r in parse(base['CROSSWALK.tsv']['content'])[1]:assert cross[r['eid']]==r
homes=rows(D/'VOL_III_D_SCHEMES_STACKS_HOMES.tsv');assert len(homes)==422
newhomes=[r for r in homes if r['eid'] in newids];assert len(newhomes)==12
assert sum(r['relation']=='special_case_of' for r in newhomes)==1
for r in newhomes:
 if r['relation']=='none':assert all(not r[k] for k in ['target_origin','target_tag','target_label','source_file','source_lines'])
 else:assert r['eid']==STEM+'corollary-free-general-linear' and r['target_origin']=='stacks a04446e' and r['target_tag']=='06PH'
oldhome=parse(base['VOL_III_D_SCHEMES_STACKS_HOMES.tsv']['content'])[1];assert homes[:len(oldhome)]==oldhome
text=(D/'stacks_units/RECORDS.jsonl').read_text();assert text.startswith(base['stacks_units/RECORDS.jsonl']['content'])
records=[json.loads(x) for x in text.splitlines()];rm={r['label']:r for r in records};assert len(rm)==len(records)==222
for n,h in base['_native_files'].items():
 if n!='stacks_units/RECORDS.jsonl':assert H(D/n)==h,n
for u in units:
 r=rm[u['native_label']];same=[e for e,t in whole.items() if t==u['label']]
 assert r['renders']==u['eid'] and r['paper_label']==u['label'] and r['index_eid']==same and not r['same_as']
 assert r['kind']==u['native_kind'] and r['licence']=='CC0-1.0' and r['status']=='checked'
 assert H(D/u['unit_file'])==u['unit_sha256'] and r['unit_file']==cross[u['eid']]['unit_file']
 assert all(e in cur for e in r['checks'])
 for x in r['uses']:
  if x.startswith('stacks:'):assert x[7:] in set(tags.values())
  elif x.startswith('unit:'):assert x[5:] in rm
  else:assert x.startswith('bib:')
assert len(rows(D/'STACKS_ERRATA.tsv'))==28
old_err=parse(base['STACKS_ERRATA.tsv']['content'])[1];assert rows(D/'STACKS_ERRATA.tsv')[:len(old_err)]==old_err
for n,m in metadata['updates'].items():assert H(D/n)==m['after_sha256']
oldbib=bib_entries(base['VOL_III_D_SCHEMES_references.bib']['content']);newbib=bib_entries((D/'VOL_III_D_SCHEMES_references.bib').read_text());bm={r['citation_key']:r for r in newbib}
assert len(bm)==len(newbib)==len(oldbib)+4
for r in oldbib:
 z=bm[r['citation_key']]
 if r['citation_key']=='Stacks':assert all(z.get(k)==v for k,v in r.items()) and set(z)-set(r)=={'verification_scope_paper20'}
 else:assert z==r
result=dict(status='PASS',phase='postcommit',recorded_at=datetime.now(timezone.utc).isoformat(),outputs_verified=len(receipt['output_sha256']),printed_units_added=12,native_units_total=222,inventory_rows=7932,inventory_sha256=H(D/'VOL_III_D_SCHEMES_inventory.tsv'),current_events_total=len(current),current_events_added=len(events),crosswalk_total=284,homes_total=422,errata_total=28,whole_same_links_added=1,historical_INDEX_associations_added=34,historical_promotions=0,prior_native_bytes_preserved=True,prior_inventory_proof_fields_preserved=True,approved_routing_exception='MP-SA23-060: III.D with explicit III.C finite-constant boundary',headers_exact=True,references_closed=True,existing_master_changed_fields={'Stacks':['verification_scope_paper20 added; every old field preserved']},required_subject_areas_present=True,new_question_parent_object_references_closed=True,canonical_question_rows_added=5,canonical_object_rows_added=5,new_index_provenance_prefix='ours:',paper_examples_keep_native_example_and_INDEX_counterexample=True,mathematical_computation=False,central_mutations=0,receipt_sha256=H(O/(P+'integration_receipt.json')))
(O/(P+'postintegration_validation.json')).write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
