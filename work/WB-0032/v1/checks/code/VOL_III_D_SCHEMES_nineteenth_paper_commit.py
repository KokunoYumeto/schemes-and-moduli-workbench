#!/usr/bin/env python3
"""Guarded XIX central transaction. Nothing is applied without --commit and a PASS gate."""
from pathlib import Path
import argparse,csv,hashlib,io,json,re
from VOL_III_D_SCHEMES_first_paper_records import SCHEMAS,EVENT_FIELDS,CROSS_FIELDS
W=Path(__file__).resolve().parents[2];D=W/'deliverables';A=D/'records/sa23_audit/PAPER19'
TMP=W/'work/unit_checks/paper19';PRE='VOL_III_D_SCHEMES_PAPER19_';STEM='E:VOL_III_D_SCHEMES:'
REC='records/sa23_audit/PAPER19/'+PRE
P='papers/19_equivariant_cohomology/VOL_III_D_SCHEMES_19_equivariant_cohomology.tex'
B='papers/19_equivariant_cohomology/VOL_III_D_SCHEMES_19_references.bib'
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
units=load('prepared_entries.json');identity=rows(A/(PRE+'identity_map_v3.tsv'));plan=load('transaction_plan.json')
baseline=load('central_input_manifest.json');metadata=load('metadata_manifest.json');nv=load('native_validation.json');im=load('import_manifest.json')
classification=load('index_metadata.json');assert H(A/(PRE+'index_metadata.json'))==plan['index_metadata_sha256']
assert len(units)==22 and len(identity)==12
SHA=H(D/P);assert SHA==plan['source_sha256']==nv['paper_sha256']==im['paper_sha256']
assert H(D/B)==plan['bibliography_sha256']==metadata['bibliography_sha256']
assert H((D/P).with_suffix('.pdf'))==plan['pdf_sha256']
assert H(A/(PRE+'identity_review_v3.md'))==plan['identity_review_sha256']
assert nv['status']=='PASS' and nv['unit_count']==22 and im['status']=='READY: actual recorded events only'
for u in units:assert H(W/u['staged_file'])==u['unit_sha256']==nv['unit_sha256'][u['label']]
for name,b in baseline.items():
 if not name.startswith('_'):assert H(D/name)==b['sha256'],'Central guard changed: '+name
oldfiles={str(p.relative_to(D)):H(p) for p in sorted((D/'stacks_units').rglob('*')) if p.is_file()}
assert oldfiles==baseline['_native_files']
for name,m in metadata['updates'].items():
 old=(D/name).read_text();assert H(D/name)==m['before_sha256'],'Metadata guard changed: '+name
 if 'replace_exact' in m:
  x=m['replace_exact'];assert old.count(x['old'])==1
  assert m['content']==old.replace(x['old'],x['new'],1)+m['appended_text']
  assert name=='VOL_III_D_SCHEMES_references.bib'
  assert x['old'].replace('title={Cohomologie de diagrammes de topos et applications}','title={Cohomologie de diagrammes}',1)==x['new']
 else:assert m['content'].startswith(old)
 assert hashlib.sha256(m['content'].encode()).hexdigest()==m['after_sha256']
for f in im['source_files']:assert H(W/f['path'])==f['sha256'],f['path']
gp=D/'checks/records/VOL_III_D_SCHEMES_19_publication_gate.json';gate=json.loads(gp.read_text()) if gp.exists() else None
if gate:
 assert gate['publication_gate']=='PASS' and gate['tex_sha256']==SHA
 assert gate['bibliography_sha256']==H(D/B) and gate['pdf_sha256']==H((D/P).with_suffix('.pdf'))
 assert gate['printed_units']==gate['stacks_native_units']==22 and gate['whole_same_identity_count']==7
 for key in ['source_identity_review','stacks_comparison','native_validation']:
  bound=gate[key];assert H(D/bound['path'])==bound['sha256'],key
if args.commit:assert gate,'Publication gate absent; no central write permitted.'
gatesha=H(gp) if gate else None
own=rows(A/(PRE+'own_events.tsv'));external=rows(A/(PRE+'import_events.tsv'));events=own+external
assert len(events)==im['total_events'] and len(own)==im['own_events'] and len(external)==im['external_events']
assert len({r['event_id'] for r in events})==len(events)
assert not {r['event_id'] for r in events}&{r['event_id'] for r in rows(D/'CHECK_EVENTS.tsv')}
by={u['label']:u for u in units};newids={u['eid'] for u in units};sourceids={r['source_eid'] for r in identity}
whole={r['source_eid']:r['proposed_whole_same_target'] for r in identity if r['proposed_whole_same_target']};assert len(whole)==7
source={r['eid']:r for r in rows(W/'source/RESULTS_LEDGER_20261128/tables/ENTRIES.tsv')}
oldindex={r['eid']:r for r in rows(D/'INDEX_STAGING/ENTRIES.tsv')}
invfields,oldinv=read(D/'VOL_III_D_SCHEMES_inventory.tsv');inv={r['item_id']:dict(r) for r in oldinv};before={k:dict(v) for k,v in inv.items()}
assert sourceids<=set(inv)&set(source) and not newids&set(inv)
idx={n:[] for n in SCHEMAS};cross=[];ue={l:[] for l in by}
for r in events:
 assert r['statement_id'] in sourceids|newids
 idx['CHECKS.tsv'].append(dict(eid=r['statement_id'],date=r['date'],who=r['who'],type=r['type'],scope=r['scope'],found=r['outcome'],record_at=r['record_at'],recorded_by=BY))
 for l in filter(None,r['unit_labels'].split(' ; ')):assert l in by;ue[l].append(r['event_id'])
for u in units:
 l=u['label'];eid=u['eid'];same=[x for x in u['same_as'].split(' ; ') if x]
 assert any(e.endswith('-root') for e in ue[l]),('No actual root paper event',l)
 aliases=['VOL_III_D_SCHEMES:'+l]+[a for e in same for a in source[e]['run_ids'].split(' ; ')]
 idx['ENTRIES.tsv'].append(dict(eid=eid,kind=u['index_kind'],statement_at=u['statement_at'],also_at='',run_ids=' ; '.join(dict.fromkeys(aliases)),proof_at=u['proof_at'],questions=u['questions'],objects=u['objects'],provenance='ours: VOL_III_D_SCHEMES, current exposition by '+BY+'. Exact known/source credit: '+u['credit'],recorded_by=BY,date=DATE))
 inv[eid]=dict(item_id=eid,source_run='VOL_III_D_SCHEMES',source_file=u['statement_at'],kind=u['kind'],statement_short=u['full_hypothesis_scope'],volume='III.D',paper=P,printed_label=l,merged_into='',same_as=u['same_as'],state='printed; checked in this run',recorded_checks='',your_check=' ; '.join(ue[l]),check_outcome='Publication and native gates PASS at their recorded hashes. Actual source, proof, statement-only, later-exposure, native and page activities retain distinct scopes; no mathematical executable computation claimed.',credited_to=u['credit'],notes='Grothendieck-topos convention. Native same_as is blank; source equality only at exact whole scope. Local harness is not an upstream Stacks Makefile extension build. Illusie original chapter body unavailable.')
 cross.append(dict(paper=P,paper_label=l,eid=eid,consolidated_ids=u['same_as'],unit_file=u['unit_file'],stacks_relation='none',check=' ; '.join(ue[l])))
for i,m in enumerate(identity,1):
 eid=m['source_eid'];old=inv[eid]
 old['your_check']=add(old['your_check'],f'CE-VOL-III-D-19-SCOPE-{i:02d}')
 old['check_outcome']=add(old['check_outcome'],'Paper XIX: '+m['full_statement_comparison'])
 old['notes']=add(old['notes'],'Paper XIX '+m['relation']+': '+m['scope_boundary'])
 old['paper']=add(old['paper'],P);old['printed_label']=add(old['printed_label'],m['target_labels'])
 entry=dict(oldindex.get(eid,source[eid]));entry['also_at']=add(entry['also_at'],'source/returns/OQ1022/Q28-solution.md:'+m['source_statement_lines']+' ; source/returns/LQ1023/Q28-solution.md:'+m['source_statement_lines'])
 entry['questions']=add(entry['questions'],classification['source_entry_tags'][eid]['questions'])
 entry['objects']=add(entry['objects'],classification['source_entry_tags'][eid]['objects'])
 if eid in whole:
  l=whole[eid];assert l in m['target_labels'].split(' ; ')
  old['same_as']=add(old['same_as'],STEM+l);old['merged_into']=add(old['merged_into'],STEM+l);old['state']=add(old['state'],'consolidated into equal printed unit')
  entry['also_at']=add(entry['also_at'],entry['statement_at']);entry['statement_at']=by[l]['statement_at'];entry['proof_at']=by[l]['proof_at']
 else:old['state']=add(old['state'],'Paper XIX scoped comparison; no whole merge')
 idx['ENTRIES.tsv'].append(entry)
links=load('planned_links.json');assert sum(r['kind']=='same' for r in links)==7
for r in links:idx['LINKS.tsv'].append(dict(r,via='',written_at='read: '+REC+'identity_review_v3.md ; '+REC+'unit_outline_v3.tsv',recorded_by=BY,date=DATE))
idx['QUESTIONS.tsv'] += classification['question_rows']
idx['OBJECTS.tsv'] += classification['object_rows']
history=rows(A/(PRE+'historical_index_checks.tsv'));assert len(history)==10;idx['CHECKS.tsv']+=history
for eid,old in before.items():
 for k in ['volume','recorded_checks','credited_to','source_run','source_file','kind']:assert inv[eid][k]==old[k],(eid,k)
 if eid not in sourceids:assert inv[eid]==old
 for k in ['paper','printed_label','your_check','same_as','merged_into']:
  assert all(x in inv[eid][k].split(' ; ') for x in old[k].split(' ; ') if x and x!='none yet'),(eid,k)
 if eid in sourceids-set(whole):assert inv[eid]['same_as']==old['same_as'] and inv[eid]['merged_into']==old['merged_into']
homes=[];records=[];outputs={};native_by={u['native_label']:u for u in units}
for u in units:
 same=[x for x in u['same_as'].split(' ; ') if x];l=u['label']
 homes.append(dict(eid=u['eid'],consolidates=u['same_as'],relation='none',target_origin='',target_tag='',target_label='',source_file='',source_lines='',hypothesis_map=u['full_hypothesis_scope'],conclusion_map='No equal complete Stacks statement among27 fully compared candidates. Known inputs remain cited separately.',extends_chapter='sites-cohomology',placement_group='Paper XIX: equivariant cohomology',unit_file=u['unit_file'],read_at=REC+'stacks_full_comparisons_v3.tsv',status='checked; complete native unit and local harness PASS; upstream Makefile packaging separate',recorded_by=BY,date=DATE))
 unit_text=(W/u['staged_file']).read_text()
 cited=sorted({k.strip() for group in re.findall(r'\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}',unit_text) for k in group.split(',')})
 uses=list(dict.fromkeys(u['native_external_inputs']+['unit:'+x for x in u['native_dependencies']]+['bib:'+k for k in cited]))
 records.append(dict(label=u['native_label'],paper_label=l,kind=u['native_kind'],renders=u['eid'],index_eid=same,same_as='',credit=u['credit'],provenance=dict(result='ours: Current exposition by '+BY,unit_writer=u['native_writer'],source_identity=same,clause_coverage={m['source_eid']:m['relation'] for m in identity if l in m['target_labels'].split(' ; ')},source_sha256=SHA,bibliography_sha256=H(D/B),unit_sha256=u['unit_sha256'],original_unit_sha256=u['original_unit_sha256'],native_successor_changed=u['native_successor_changed'],earlier_provenance={e:source[e]['provenance'] for e in same}),uses=uses,checks=ue[l],status='checked',licence='CC0-1.0',extends_chapter='sites-cohomology',unit_file=u['unit_file']))
 assert not records[-1]['same_as'] and records[-1]['renders']==u['eid']
 outputs[u['unit_file']]=(W/u['staged_file']).read_text()
# The bibliography fragment belongs to the native extension; no existing file is replaced.
nativebib='checks/stacks_units/sites-cohomology/sites-cohomology.bib'
assert not (D/nativebib).exists()
nb=W/nv['native_bibliography_path'];assert H(nb)==nv['native_bibliography_sha256'];outputs[nativebib]=nb.read_text()
outputs['checks/stacks_units/PAPER19_UNIT_ORDER.txt']='\n'.join(native_by[n]['unit_file'] for n in nv['unit_order'])+'\n'
oldrecords=[json.loads(x) for x in (D/'stacks_units/RECORDS.jsonl').read_text().splitlines()]
assert not {r['label'] for r in records}&{r['label'] for r in oldrecords}
assert all(r['renders'].startswith(STEM) and isinstance(r['index_eid'],list) for r in oldrecords+records)
output_rows={}
for name,schema in SCHEMAS.items():
 fields=schema.split();keys={'LINKS.tsv':['a','kind','b'],'CHECKS.tsv':['eid','date','who','type','scope'],'TODO.tsv':['action','target']}.get(name,[fields[0]])
 dest='INDEX_STAGING/'+name;outputs[dest],output_rows[dest]=merge(dest,idx[name],fields,keys)
for name,new,fields,keys in [('VOL_III_D_SCHEMES_inventory.tsv',list(inv.values()),invfields,['item_id']),('CHECK_EVENTS.tsv',[{k:r[k] for k in EVENT_FIELDS} for r in events],EVENT_FIELDS,['event_id']),('CROSSWALK.tsv',cross,CROSS_FIELDS,['eid']),('VOL_III_D_SCHEMES_STACKS_HOMES.tsv',homes,read(D/'VOL_III_D_SCHEMES_STACKS_HOMES.tsv')[0],['eid','relation','target_origin','target_tag','target_label','unit_file']),('STACKS_ERRATA.tsv',rows(A/(PRE+'staged_errata.tsv')),read(D/'STACKS_ERRATA.tsv')[0],['tag','label','line'])]:
 outputs[name],output_rows[name]=merge(name,new,fields,keys)
oldrecordbytes=(D/'stacks_units/RECORDS.jsonl').read_text()
assert oldrecordbytes.endswith('\n')
outputs['stacks_units/RECORDS.jsonl']=oldrecordbytes+''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records)
for name,m in metadata['updates'].items():outputs[name]=m['content']
assert len(inv)==plan['projected_inventory']==7920
assert len(output_rows['CROSSWALK.tsv'])==272 and len(oldrecords+records)==210
assert len(output_rows['VOL_III_D_SCHEMES_STACKS_HOMES.tsv'])==410 and len(output_rows['STACKS_ERRATA.tsv'])==25
assert len(output_rows['CHECK_EVENTS.tsv'])==baseline['CHECK_EVENTS.tsv']['rows']+len(events)
assert len(output_rows['INDEX_STAGING/CHECKS.tsv'])==baseline['INDEX_STAGING/CHECKS.tsv']['rows']+len(events)+10
qmap={r['qid']:r for r in output_rows['INDEX_STAGING/QUESTIONS.tsv']};omap={r['oid']:r for r in output_rows['INDEX_STAGING/OBJECTS.tsv']}
allowed={'theorem','proposition','lemma','corollary','computation','counterexample','construction','conjecture','claim'}
for r in output_rows['INDEX_STAGING/ENTRIES.tsv']:
 if r['eid'] in newids|sourceids:
  assert r['kind'] in allowed
  assert set(classification['area_qids'])<=set(r['questions'].split(' ; '))<=set(qmap)
  assert r['objects'] and set(r['objects'].split(' ; '))<=set(omap)
  if r['eid'] in newids:assert r['provenance'].startswith('ours:')
for r in classification['question_rows']:
 assert all(x in qmap for x in filter(None,r['parent'].split(' ; ')))
 assert all(x in omap for x in filter(None,r['objects'].split(' ; ')))
summary=dict(status='READY DRY RUN' if gate else 'READY DRY RUN; publication gate pending',paper=P,source_sha256=SHA,bibliography_sha256=H(D/B),pdf_sha256=H((D/P).with_suffix('.pdf')),publication_gate_sha256=gatesha,
 printed_units=22,native_units_added=22,native_units_total=210,crosswalk_total=272,source_identities=12,source_index_admissions=len(sourceids-set(oldindex)),source_inventory_admissions=0,whole_same_links=7,settlement_links=0,
 current_events_added=len(events),own_events=len(own),external_events=len(external),historical_index_events_added=10,historical_promotions=0,inventory_rows=len(inv),current_events_total=len(output_rows['CHECK_EVENTS.tsv']),homes_total=410,errata_total=25,
 native_build_scope=nv['compiler_scope'],index_rows={k:len(v) for k,v in output_rows.items() if k.startswith('INDEX_STAGING/')},output_sha256={k:hashlib.sha256(v.encode()).hexdigest() for k,v in outputs.items()},metadata_files=list(metadata['updates']),central_mutations=0)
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
