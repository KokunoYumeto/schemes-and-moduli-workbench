#!/usr/bin/env python3
"""Guarded XX transaction: default dry run; apply only after explicit root approval."""
from pathlib import Path
import argparse,csv,hashlib,io,json,re
from VOL_III_D_SCHEMES_first_paper_records import SCHEMAS,EVENT_FIELDS,CROSS_FIELDS
from VOL_III_D_SCHEMES_refresh_workbench import bib_entries,group
W=Path(__file__).resolve().parents[2];D=W/'deliverables';A=D/'records/sa23_audit/PAPER20'
TMP=W/'work/unit_checks/paper20';PRE='VOL_III_D_SCHEMES_PAPER20_';STEM='E:VOL_III_D_SCHEMES:'
REC='records/sa23_audit/PAPER20/'+PRE
P='paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex'
B='paper/VOL_III_D_SCHEMES_20_references.bib'
BY='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed; /root/sa23_audit';DATE='2026-11-30'
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--commit',action='store_true');args=ap.parse_args()
def read(p):
 with Path(p).open(newline='') as f:
  rd=csv.DictReader(f,delimiter='\t');rs=list(rd)
  assert all(None not in r and all(v is not None for v in r.values()) for r in rs),p
  return rd.fieldnames,rs
def rows(p):return read(p)[1]
def load(n):return json.loads((A/(PRE+n)).read_text())
def add(a,b):return ' ; '.join(dict.fromkeys(x for x in (a+' ; '+b).split(' ; ') if x and x!='none yet'))
def merge(name,new,fields,keys):
 head,old=read(D/name);assert head==fields,(name,head)
 out={tuple(r[k] for k in keys):r for r in old};assert len(out)==len(old),name
 for r in new:
  assert set(r)<=set(fields),(name,set(r)-set(fields))
  out[tuple(r[k] for k in keys)]={k:r.get(k,'') for k in fields}
 s=io.StringIO(newline='');wr=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');wr.writeheader();wr.writerows(out.values())
 return s.getvalue(),list(out.values())
units=load('prepared_entries.json');identity=rows(A/(PRE+'identity_map_effective.tsv'));plan=load('transaction_plan.json')
baseline=load('central_input_manifest.json');metadata=load('metadata_manifest.json');nv=load('native_validation.json');im=load('import_manifest.json')
classification=load('index_metadata.json');addendum=load('rigidity_metadata_addendum.json')
assert len(units)==12 and len(identity)==19
SHA=H(D/P);assert SHA==plan['source_sha256']==nv['paper_sha256']==im['paper_sha256']
assert H(D/B)==plan['bibliography_sha256']==metadata['bibliography_sha256']
assert H((D/P).with_suffix('.pdf'))==plan['pdf_sha256']==metadata['pdf_sha256']
for name,key in [('identity_review_v2.md','identity_review_sha256'),('identity_map_effective.tsv','effective_identity_map_sha256'),('index_metadata.json','index_metadata_sha256'),('rigidity_metadata_addendum.json','rigidity_metadata_addendum_sha256')]:assert H(A/(PRE+name))==plan[key],name
for name,key in [('VOL_III_D_SCHEMES_20_mapping_root_admission.json','source_mapping_admission_sha256'),('VOL_III_D_SCHEMES_20_mapping_root_successor.json','source_mapping_successor_sha256')]:assert H(D/'records/paper20_root'/name)==plan[key]
assert nv['status']=='PASS' and nv['unit_count']==12 and im['status']=='READY: actual recorded events only'
for u in units:assert H(W/u['staged_file'])==u['unit_sha256']==nv['unit_sha256'][u['label']]
for name,b in baseline.items():
 if not name.startswith('_'):assert H(D/name)==b['sha256'],'Central guard changed: '+name
oldfiles={str(p.relative_to(D)):H(p) for p in sorted((D/'stacks_units').rglob('*')) if p.is_file()}
assert oldfiles==baseline['_native_files']
for name,m in metadata['updates'].items():
 old=(D/name).read_text();assert H(D/name)==m['before_sha256'],'Metadata guard changed: '+name
 if 'replace_exact' in m:
  x=m['replace_exact'];assert old.count(x['old'])==1 and name=='VOL_III_D_SCHEMES_references.bib'
  assert m['content']==old.replace(x['old'],x['new'],1)+m['appended_text']
  before=bib_entries(x['old'])[0];after=bib_entries(x['new'])[0]
  assert all(after.get(k)==v for k,v in before.items())
  assert set(after)-set(before)=={'verification_scope_paper20'}
 else:assert m['content'].startswith(old)
 assert hashlib.sha256(m['content'].encode()).hexdigest()==m['after_sha256']
for name,h in metadata['individual_paper_files'].items():assert H(D/name)==h,name
if metadata['upstream_build']:
 a=metadata['upstream_build'];assert H(D/a['path'])==a['sha256']
 build=json.loads((D/a['path']).read_text());assert build['make_exit_code']==0 and build['pdf_exists']
 assert isinstance(a['pages'],int) and a['pages']>0 and build['pages']==a['pages']
 assert build['completed_auxiliary_targets']==build['expected_auxiliary_targets']==118
 assert not build['undefined_references_or_citations'] and not build['overfull_pt'] and not build['multiply_defined_label_warnings']
for f in im['source_files']:assert H(W/f['path'])==f['sha256'],f['path']
for p,h in nv['sealed_files'].items():assert H(W/p)==h,p
gp=D/'checks/records/VOL_III_D_SCHEMES_20_publication_gate.json';gate=json.loads(gp.read_text()) if gp.exists() else None
if gate:
 assert gate['publication_gate']=='PASS' and gate['tex_sha256']==SHA
 assert gate['bibliography_sha256']==H(D/B) and gate['pdf_sha256']==H((D/P).with_suffix('.pdf'))
if args.commit:
 assert gate,'Publication gate absent; no central write permitted.'
 assert not metadata['upstream_pending'],'Actual proposed222 build not yet bound.'
gatesha=H(gp) if gate else None
own=rows(A/(PRE+'own_events.tsv'));external=rows(A/(PRE+'import_events.tsv'));events=own+external
assert len(events)==im['total_events'] and len(own)==im['own_events']==32 and len(external)==im['external_events']
assert len({r['event_id'] for r in events})==len(events)
assert not {r['event_id'] for r in events}&{r['event_id'] for r in rows(D/'CHECK_EVENTS.tsv')}
by={u['label']:u for u in units};newids={u['eid'] for u in units};sourceids={r['eid'] for r in identity}
whole={r['eid']:r['same_target'] for r in identity if r['same_target']}
assert whole=={'E:RESEARCH_SA23:geo-Kd':'corollary-free-general-linear'}
source={r['eid']:r for r in load('source_index_entries.json')};assert set(source)==sourceids
oldindex={r['eid']:r for r in rows(D/'INDEX_STAGING/ENTRIES.tsv')};assert not sourceids&set(oldindex)
invfields,oldinv=read(D/'VOL_III_D_SCHEMES_inventory.tsv');inv={r['item_id']:dict(r) for r in oldinv};before={k:dict(v) for k,v in inv.items()}
assert sourceids<=set(inv) and not newids&set(inv)
idx={n:[] for n in SCHEMAS};cross=[];ue={l:[] for l in by}
for r in events:
 assert r['statement_id'] in sourceids|newids
 idx['CHECKS.tsv'].append(dict(eid=r['statement_id'],date=r['date'],who=r['who'],type=r['type'],scope=r['scope'],found=r['outcome'],record_at=r['record_at'],recorded_by=BY))
 for l in filter(None,r['unit_labels'].split(' ; ')):assert l in by;ue[l].append(r['event_id'])
for u in units:
 l=u['label'];eid=u['eid'];same=[x for x in u['same_as'].split(' ; ') if x]
 assert f'CE-VOL-III-D-20-native-{list(by).index(l)+1:02d}-root' in ue[l]
 aliases=['VOL_III_D_SCHEMES:'+l]+[a for e in same for a in source[e]['run_ids'].split(' ; ')]
 idx['ENTRIES.tsv'].append(dict(eid=eid,kind=u['index_kind'],statement_at=u['statement_at'],also_at='',run_ids=' ; '.join(dict.fromkeys(aliases)),proof_at=u['proof_at'],questions=u['questions'],objects=u['objects'],provenance=u['provenance'],recorded_by=BY,date=DATE))
 inv[eid]=dict(item_id=eid,source_run='VOL_III_D_SCHEMES',source_file=u['statement_at'],kind=u['kind'],statement_short=u['full_hypothesis_scope'],volume='III.D',paper=P,printed_label=l,merged_into='',same_as=u['same_as'],state='printed; checked in this run',recorded_checks='',your_check=' ; '.join(ue[l]),check_outcome='Publication and native gates PASS at their recorded hashes. Original reproofs, later comparisons, paper/native checks, one finite execution and page readings retain their separate actual scopes.',credited_to=u['credit'],notes='Only geo-Kd is whole-equal to an earlier ledger statement; no broad question is settled. Native same_as is blank. No local compiler run is claimed; the separate upstream Makefile trial has its actual receipt.')
 cross.append(dict(paper=P,paper_label=l,eid=eid,consolidated_ids=u['same_as'],unit_file=u['unit_file'],stacks_relation=u['proposed_stacks_relation'],check=' ; '.join(ue[l])))
for i,m in enumerate(identity,1):
 eid=m['eid'];old=inv[eid]
 old['your_check']=add(old['your_check'],f'CE-VOL-III-D-20-SCOPE-{i:02d}')
 old['check_outcome']=add(old['check_outcome'],'Paper XX '+m['relation']+': '+m['current_coverage'])
 old['notes']=add(old['notes'],'Paper XX source boundary: '+m['scope_boundary'])
 old['paper']=add(old['paper'],P);old['printed_label']=add(old['printed_label'],m['target_labels'])
 entry=dict(source[eid])
 if eid in whole:
  l=whole[eid];old['same_as']=add(old['same_as'],STEM+l);old['merged_into']=add(old['merged_into'],STEM+l);old['state']=add(old['state'],'consolidated into equal printed unit')
  entry['also_at']=add(entry['also_at'],entry['statement_at']);entry['statement_at']=by[l]['statement_at'];entry['proof_at']=by[l]['proof_at']
 else:old['state']=add(old['state'],'Paper XX clause comparison; no whole merge')
 if eid=='E:DOSSIER_EGA_SGA:MP-SA23-060':
  old['volume']='III.D'
  old['notes']=add(old['notes'],'Explicit mixed boundary: general finite-locally-free Hopf torsors, alpha_p and nonflat affine cocycles are III.D; the finite-constant fundamental-group classification remains III.C. No entire compound question is closed.')
 idx['ENTRIES.tsv'].append(entry)
links=load('planned_links.json');assert sum(r['kind']=='same' for r in links)==1 and not any(r['kind']=='settles' for r in links)
for r in links:idx['LINKS.tsv'].append(dict(r,via='',written_at='read: '+REC+'identity_review_v2.md ; '+REC+'rigidity_metadata_addendum.md ; '+REC+'unit_outline_v2.tsv',recorded_by=BY,date=DATE))
idx['QUESTIONS.tsv']+=classification['question_rows'];idx['OBJECTS.tsv']+=classification['object_rows']
history=rows(A/(PRE+'historical_index_checks.tsv'));assert len(history)==34;idx['CHECKS.tsv']+=history
for eid,old in before.items():
 for k in ['recorded_checks','credited_to','source_run','source_file','kind']:assert inv[eid][k]==old[k],(eid,k)
 if eid!='E:DOSSIER_EGA_SGA:MP-SA23-060':assert inv[eid]['volume']==old['volume']
 if eid not in sourceids:assert inv[eid]==old
 for k in ['paper','printed_label','your_check','same_as','merged_into']:
  assert all(x in inv[eid][k].split(' ; ') for x in old[k].split(' ; ') if x and x!='none yet'),(eid,k)
 if eid in sourceids-set(whole):assert inv[eid]['same_as']==old['same_as'] and inv[eid]['merged_into']==old['merged_into']
homes=rows(A/(PRE+'stacks_homes_proposed_v2.tsv'));records=[];outputs={};native_by={u['native_label']:u for u in units}
for h in homes:
 u=next(x for x in units if x['eid']==h['eid']);h['consolidates']=u['same_as'];h['placement_group']='Paper XX: quotients and torsors'
 delta=addendum['unit_field_overrides']['credit']
 if delta['old'] in h['conclusion_map']:h['conclusion_map']=h['conclusion_map'].replace(delta['old'],delta['new'],1)
 h['status']='checked; sealed native unit and structural validation PASS; separate actual proposed222 Makefile trial bound by publication gate'
for u in units:
 same=[x for x in u['same_as'].split(' ; ') if x];l=u['label'];text=(W/u['staged_file']).read_text()
 cited=sorted({k.strip() for g in re.findall(r'\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}',text) for k in g.split(',')})
 uses=list(dict.fromkeys(u['native_external_inputs']+['unit:'+x for x in u['native_dependencies']]+['bib:'+k for k in cited]))
 records.append(dict(label=u['native_label'],paper_label=l,kind=u['native_kind'],renders=u['eid'],index_eid=same,same_as='',credit=u['credit'],provenance=dict(result=u['provenance'],unit_writer=u['native_writer'],source_identity=same,clause_coverage={m['eid']:m['relation'] for m in identity if l in m['target_labels'].split(' ; ')},source_sha256=SHA,bibliography_sha256=H(D/B),unit_sha256=u['unit_sha256'],earlier_provenance={e:source[e]['provenance'] for e in same}),uses=uses,checks=ue[l],status='checked',licence='CC0-1.0',extends_chapter=u['proposed_extends_chapter'],unit_file=u['unit_file']))
 assert not (D/u['unit_file']).exists();outputs[u['unit_file']]=text
# Empty per-home files are append inputs only. Never erase an existing bib.
bib_actions=[]
for b in nv['native_bibliography_inputs']:
 p=W/b['path'];assert H(p)==b['sha256'];dest=b['destination']
 if not b['keys']:bib_actions.append(dict(destination=dest,operation='skipped empty append input'));continue
 text=p.read_text();old=(D/dest).read_text() if (D/dest).exists() else ''
 existing={r['citation_key']:r for r in bib_entries(old)};incoming={r['citation_key']:r for r in bib_entries(text)}
 for k in set(existing)&set(incoming):assert existing[k]==incoming[k],('Conflicting native bibliography key',k)
 extra=[]
 for m in re.finditer(r'@\w+\s*\{',text):
  body,end=group(text,m.end()-1);key=body.split(',',1)[0].strip()
  if key not in existing:extra.append(text[m.start():end])
 if extra:outputs[dest]=(old+'\n'+'\n\n'.join(extra)+'\n') if old else text
 bib_actions.append(dict(destination=dest,operation='append absent keys',added_keys=sorted(set(incoming)-set(existing)),old_bytes_preserved=True))
outputs['checks/stacks_units/PAPER20_UNIT_ORDER.txt']='\n'.join(native_by[n]['unit_file'] for n in nv['unit_order'])+'\n'
oldrecords=[json.loads(x) for x in (D/'stacks_units/RECORDS.jsonl').read_text().splitlines()]
assert not {r['label'] for r in records}&{r['label'] for r in oldrecords}
assert all(r['renders'].startswith(STEM) and isinstance(r['index_eid'],list) for r in oldrecords+records)
output_rows={}
for name,schema in SCHEMAS.items():
 fields=schema.split();keys={'LINKS.tsv':['a','kind','b'],'CHECKS.tsv':['eid','date','who','type','scope'],'TODO.tsv':['action','target']}.get(name,[fields[0]])
 dest='INDEX_STAGING/'+name;outputs[dest],output_rows[dest]=merge(dest,idx[name],fields,keys)
for name,new,fields,keys in [('VOL_III_D_SCHEMES_inventory.tsv',list(inv.values()),invfields,['item_id']),('CHECK_EVENTS.tsv',[{k:r[k] for k in EVENT_FIELDS} for r in events],EVENT_FIELDS,['event_id']),('CROSSWALK.tsv',cross,CROSS_FIELDS,['eid']),('VOL_III_D_SCHEMES_STACKS_HOMES.tsv',homes,read(D/'VOL_III_D_SCHEMES_STACKS_HOMES.tsv')[0],['eid','relation','target_origin','target_tag','target_label','unit_file']),('STACKS_ERRATA.tsv',rows(A/(PRE+'staged_errata.tsv')),read(D/'STACKS_ERRATA.tsv')[0],['tag','label','line'])]:
 outputs[name],output_rows[name]=merge(name,new,fields,keys)
oldrecordbytes=(D/'stacks_units/RECORDS.jsonl').read_text();assert oldrecordbytes.endswith('\n')
outputs['stacks_units/RECORDS.jsonl']=oldrecordbytes+''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records)
for name,m in metadata['updates'].items():outputs[name]=m['content']
assert len(inv)==plan['projected_inventory']==7932 and len(output_rows['INDEX_STAGING/ENTRIES.tsv'])==837
assert len(output_rows['CROSSWALK.tsv'])==284 and len(oldrecords+records)==222
assert len(output_rows['VOL_III_D_SCHEMES_STACKS_HOMES.tsv'])==422 and len(output_rows['STACKS_ERRATA.tsv'])==28
assert len(output_rows['CHECK_EVENTS.tsv'])==baseline['CHECK_EVENTS.tsv']['rows']+len(events)
assert len(output_rows['INDEX_STAGING/CHECKS.tsv'])==baseline['INDEX_STAGING/CHECKS.tsv']['rows']+len(events)+34
qmap={r['qid']:r for r in output_rows['INDEX_STAGING/QUESTIONS.tsv']};omap={r['oid']:r for r in output_rows['INDEX_STAGING/OBJECTS.tsv']}
allowed={'theorem','proposition','lemma','corollary','computation','counterexample','construction','conjecture','claim'}
for r in output_rows['INDEX_STAGING/ENTRIES.tsv']:
 if r['eid'] in newids|sourceids:
  assert r['kind'] in allowed and set(classification['area_qids'])<=set(r['questions'].split(' ; '))<=set(qmap)
  assert r['objects'] and set(r['objects'].split(' ; '))<=set(omap)
  if r['eid'] in newids:assert r['provenance'].startswith('ours:')
for r in classification['question_rows']:
 assert all(x in qmap for x in filter(None,r['parent'].split(' ; '))) and all(x in omap for x in filter(None,r['objects'].split(' ; ')))
summary=dict(status='READY DRY RUN' if gate else 'READY DRY RUN; publication gate pending',paper=P,source_sha256=SHA,bibliography_sha256=H(D/B),pdf_sha256=H((D/P).with_suffix('.pdf')),publication_gate_sha256=gatesha,printed_units=12,native_units_added=12,native_units_total=222,crosswalk_total=284,source_identities=19,source_index_admissions=19,source_inventory_admissions=0,whole_same_links=1,settlement_links=0,current_events_added=len(events),own_events=32,external_events=len(external),historical_index_events_added=34,historical_promotions=0,inventory_rows=len(inv),current_events_total=len(output_rows['CHECK_EVENTS.tsv']),homes_total=422,errata_total=28,native_build_scope=nv['compiler_scope'],upstream_build=metadata['upstream_build'],native_bibliography_actions=bib_actions,index_rows={k:len(v) for k,v in output_rows.items() if k.startswith('INDEX_STAGING/')},output_sha256={k:hashlib.sha256(v.encode()).hexdigest() for k,v in outputs.items()},metadata_files=list(metadata['updates']),central_mutations=0)
(A/(PRE+'precommit_summary.json')).write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
if not args.commit:print(json.dumps({k:v for k,v in summary.items() if k!='output_sha256'},indent=2));raise SystemExit(0)
TMP.mkdir(parents=True,exist_ok=True);bp=TMP/'preintegration_baseline.json';assert not bp.exists(),'Already committed baseline exists.'
base={n:dict(sha256=H(D/n),content=(D/n).read_text()) for n in outputs if (D/n).exists()};base['_native_files']=oldfiles
bp.write_text(json.dumps(base,ensure_ascii=False)+'\n')
for name,text in outputs.items():
 p=TMP/'transaction'/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text)
for name,b in base.items():
 if not name.startswith('_'):assert H(D/name)==b['sha256'],'Concurrent writer: '+name
assert H(gp)==gatesha and H(D/P)==SHA
for name in outputs:
 p=D/name;p.parent.mkdir(parents=True,exist_ok=True);(TMP/'transaction'/name).replace(p)
assert all(H(D/n)==h for n,h in summary['output_sha256'].items())
for name,h in oldfiles.items():
 if name!='stacks_units/RECORDS.jsonl':assert H(D/name)==h
summary.update(status='COMMITTED; independent postvalidator required',central_mutations=len(outputs),inventory_output_sha256=H(D/'VOL_III_D_SCHEMES_inventory.tsv'))
(A/(PRE+'integration_receipt.json')).write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k!='output_sha256'},indent=2))
