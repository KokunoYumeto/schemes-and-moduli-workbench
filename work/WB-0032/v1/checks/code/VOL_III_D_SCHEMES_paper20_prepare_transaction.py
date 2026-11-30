#!/usr/bin/env python3
"""Stage exact Paper XX source admissions, old checks, links and central guards.

Native byte binding and actual external events are separate later adapters.
This preparer never changes central tables or accepted native units.
"""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,json,re
W=Path(__file__).resolve().parents[2];D=W/'deliverables';O=D/'records/sa23_audit/PAPER20'
P='VOL_III_D_SCHEMES_PAPER20_';STEM='E:VOL_III_D_SCHEMES:'
BY='GPT-6 Astra (OpenAI); ChatGPT Pro mode; effort not exposed; /root/sa23_audit'
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--capture-guards',action='store_true');args=ap.parse_args()
def rows(p):
 with Path(p).open(newline='') as f:
  rd=csv.DictReader(f,delimiter='\t');rs=list(rd)
  assert all(None not in r and all(v is not None for v in r.values()) for r in rs),p
  return rs
def save(n,x):(O/(P+n)).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def tsv(n,rs,fields=None):
 with (O/(P+n)).open('w',newline='') as f:
  w=csv.DictWriter(f,fields or list(rs[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rs)
def append(a,b):return ' ; '.join(dict.fromkeys(x for x in (a+' ; '+b).split(' ; ') if x))

outline=rows(O/(P+'unit_outline_v2.tsv'));identity=rows(O/(P+'identity_map_v2.tsv'));tagging=rows(O/(P+'index_tagging_v2.tsv'))
assert len(outline)==12 and len(identity)==19 and len(tagging)==12
addendum=json.loads((O/(P+'rigidity_metadata_addendum.json')).read_text())
for p,h in addendum['accepted_inputs'].items():assert H(D/p)==h,p
changed=next(r for r in identity if r['eid']==addendum['source_eid'])
for key,delta in addendum['identity_field_overrides'].items():
 assert changed[key]==delta['old'];changed[key]=delta['new']
changed_unit=next(r for r in outline if r['label']==addendum['target_label'])
for key,delta in addendum['unit_field_overrides'].items():
 assert changed_unit[key]==delta['old'];changed_unit[key]=delta['new']
credit_delta=addendum['unit_field_overrides']['credit']
effective_tag=next(r for r in tagging if r['label']==addendum['target_label'])
assert effective_tag['provenance'].count(credit_delta['old'])==1
effective_tag['provenance']=effective_tag['provenance'].replace(credit_delta['old'],credit_delta['new'],1)
successor=D/'checks/records/paper20_root/VOL_III_D_SCHEMES_20_mapping_root_successor.json'
assert H(successor)=='b2763ab6178abdc914c862fe3ae87f6663e1c94c001b169abf0ff96104c811d3'
tsv('identity_map_effective.tsv',identity)
tagby={r['label']:r for r in tagging};ids={r['eid'] for r in identity}
T=D/'paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex'
B=T.with_name('VOL_III_D_SCHEMES_20_references.bib')
assert H(T)=='036f547c6999486b037f7ef2b66e8c559e5da9689d7ffff37d8e903e14637ddd'
assert H(B)=='b7af4c7a85379ca56ffe26cb9682db5386c98992e81641d46abc700ab19cffac'
source={r['eid']:r for r in rows(W/'source/RESULTS_LEDGER_20261128/tables/ENTRIES.tsv') if r['eid'] in ids}
assert set(source)==ids
oldidx={r['eid']:r for r in rows(D/'INDEX_STAGING/ENTRIES.tsv')}
oldinv={r['item_id']:r for r in rows(D/'VOL_III_D_SCHEMES_inventory.tsv')}
assert ids<=set(oldinv)
source_rows=[]
for m in identity:
 r=dict(source[m['eid']]);r['also_at']=append(r['also_at'],m['source_locator'])
 # All original provenance/actor/date/type fields remain verbatim. Existing area
 # and object tags are also retained; exact own tagging is in the separate table.
 assert r['provenance']==source[m['eid']]['provenance']
 source_rows.append(r)
save('source_index_entries.json',source_rows)

# Canonical question parents and object references, never inferred from slugs.
qs={r['qid']:r for r in rows(W/'source/RESULTS_LEDGER_20261128/tables/QUESTIONS.tsv')}
os={r['oid']:r for r in rows(W/'source/RESULTS_LEDGER_20261128/tables/OBJECTS.tsv')}
oldq={r['qid']:r for r in rows(D/'INDEX_STAGING/QUESTIONS.tsv')}
oldo={r['oid']:r for r in rows(D/'INDEX_STAGING/OBJECTS.tsv')}
needq={x for r in source_rows+tagging for x in r['questions'].split(' ; ') if x}
todo=list(needq)
while todo:
 q=todo.pop();r=qs.get(q,oldq.get(q));assert r,q
 for p in filter(None,r['parent'].split(' ; ')):
  if p not in needq:needq.add(p);todo.append(p)
needo={x for r in source_rows+tagging for x in r['objects'].split(' ; ') if x}
for q in needq:needo.update(filter(None,qs.get(q,oldq.get(q))['objects'].split(' ; ')))
assert needo<=set(os)|set(oldo)
newq=[dict(qs[q]) for q in sorted(needq-set(oldq))]
newo=[dict(os[o]) for o in sorted(needo-set(oldo))]
classification=dict(area_qids=['Q:area-algebraic-geometry'],needed_questions=sorted(needq),needed_objects=sorted(needo),question_rows=newq,object_rows=newo,per_entry={r['eid']:dict(index_kind=r['index_kind'],questions=r['questions'],objects=r['objects'],provenance=r['provenance']) for r in tagging},source_entry_tags={r['eid']:dict(questions=r['questions'],objects=r['objects']) for r in source_rows},new_object_ids=[],crystalline_scope='Existing canonical area-question reference closure only; never a PaperXX own-unit subject tag.',object_search='Read exact canonical OBJECTS and OBJECT_MAP matches for torsor, principal bundle, classifying stack, stack, group scheme and Hopf; reused precise available canonical objects, no automatic tag from a word occurrence.')
save('index_metadata.json',classification)
tsv('canonical_question_imports.tsv',newq,fields=['qid','question','parent','objects','asked_at','recorded_by','date'])
tsv('canonical_object_imports.tsv',newo,fields=['oid','name','also_written_as','defined_at','recorded_by','date'])

units=[]
whole={r['eid']:r['same_target'] for r in identity if r['same_target']};assert whole=={'E:RESEARCH_SA23:geo-Kd':'corollary-free-general-linear'}
for u in outline:
 l=u['label'];z=dict(u);z.update(tagby[l]);z.update(same_as=' ; '.join(e for e,t in whole.items() if t==l),dependencies=' ; '.join(STEM+x for x in filter(None,u['dependencies'].split(' ; '))),paper_sha256=H(T),bibliography_sha256=H(B),native_status='PENDING separate sealed native binding',native_writer='GPT-6 Astra (OpenAI); ChatGPT Pro mode; effort not exposed; /root/quotient_blind, later source-aware export')
 units.append(z)
save('prepared_entries_pending_native.json',units)
links=[]
for u in units:
 for old in filter(None,u['same_as'].split(' ; ')):
  m=next(r for r in identity if r['eid']==old)
  links.append(dict(a=u['eid'],kind='same',b=old,map=m['current_coverage']+' '+m['scope_boundary']))
 for dep in filter(None,u['dependencies'].split(' ; ')):
  links.append(dict(a=u['eid'],kind='rests_on',b=dep,map=u['dependency_qualification']))
for e in ['E:RESEARCH_SA23:geo-Ka','E:RESEARCH_SA23:geo-Kc']:
 m=next(r for r in identity if r['eid']==e);l=m['target_labels'].split(' ; ')[0]
 links.append(dict(a=STEM+l,kind='sharpens',b=e,map=addendum['qualified_sharpens_map'] if e==addendum['source_eid'] else m['current_coverage']+' '+m['scope_boundary']))
for q in rows(O/(P+'question_coverage_v2.tsv')):
 for l in q['target_labels'].split(' ; '):
  unit=next(u for u in outline if u['label']==l)
  links.append(dict(a=STEM+l,kind='partly_settles',b=q['qid'],map='This entry proves the precise clause: '+unit['full_hypothesis_scope']+' Remaining source-question boundary: '+q['remaining_scope']+' The other printed entries have their own separate clause links.'))
assert len({(r['a'],r['kind'],r['b']) for r in links})==len(links)
assert sum(r['kind']=='same' for r in links)==1 and not any(r['kind']=='settles' for r in links)
adj={u['eid']:[] for u in units}
for r in links:
 assert r['a']!=r['b']
 if r['kind']=='rests_on':assert r['b'] in adj;adj[r['a']].append(r['b'])
def visit(x,path):
 assert x not in path,('cycle',x,path)
 for y in adj[x]:visit(y,path+[x])
for x in adj:visit(x,[])
save('planned_links.json',links)

# Historical imports are INDEX CHECKS only, not current CHECK_EVENTS.
catalog=W/'source/RESULTS_LEDGER_20261128/tables/CHECKS.tsv'
selected=[(i,r) for i,r in enumerate(rows(catalog),2) if r['eid'] in ids];assert len(selected)==34
existing=rows(D/'INDEX_STAGING/CHECKS.tsv');key=('eid','date','who','type','scope');full=('eid','date','who','type','record_at','found')
seen={tuple(r[k] for k in key) for r in existing};represented={tuple(r[k] for k in full) for r in existing}
history=[];normal=[]
for i,r in selected:
 if tuple(r[k] for k in full) in represented:continue
 z=dict(r);collision=tuple(z[k] for k in key) in seen
 if collision:z['scope']+=' [Historical source record: '+r['record_at']+'; source catalog row '+str(i)+']'
 assert tuple(z[k] for k in key) not in seen
 seen.add(tuple(z[k] for k in key));represented.add(tuple(r[k] for k in full));history.append(z)
 normal.append(dict(source_catalog_row=i,eid=r['eid'],original_record_at=r['record_at'],original_row_sha256=hashlib.sha256(json.dumps(r,sort_keys=True,separators=(',',':')).encode()).hexdigest(),scope_disambiguated=collision,transformation='Original source locator appended solely to distinguish a historical scope collision.' if collision else 'Original normalized ledger row retained unchanged.'))
tsv('historical_index_checks.tsv',history,fields=list(selected[0][1]))
save('historical_collision_receipt.json',dict(source_catalog_sha256=H(catalog),selected_associations=34,events_to_add_to_INDEX=len(history),events_to_add_to_current_CHECK_EVENTS=0,scope_disambiguations=sum(r['scope_disambiguated'] for r in normal),normalizations=normal,shared_finite_program='Original cote26 certificate is one execution projected to C089 and C093; two statement associations are not two runs. See historical_check_audit.tsv for both original physical locators.',historical_promotions=0,source_reruns=0,central_mutations=0))

# Nineteen actual source-to-target comparisons are a documentary check type,
# separately from the twelve actual V1 proof checks and the one V2 delta check.
own=rows(O/(P+'expert_events_v1.tsv'))+rows(O/(P+'delta_events_v2.tsv'))
assert len(own)==13
for r in own:
 if not r['statement_id']:
  r['statement_id']=STEM+'theorem-hopf-torsors'
  r['scope']+=' Canonical index anchor is main C; the one actual delta event retains all three affected labels rather than being copied into three events.'
for i,m in enumerate(identity,1):
 at='records/sa23_audit/PAPER20/'+P+'identity_review_v2.md'
 if m['eid']==addendum['source_eid']:at+=' ; records/sa23_audit/PAPER20/'+P+'rigidity_metadata_addendum.md'
 own.append(dict(event_id=f'CE-VOL-III-D-20-SCOPE-{i:02d}',statement_id=m['eid'],date='2026-11-30',who=BY,type='other',scope='Complete source-envelope and current target-statement comparison, recorded individually in identity_review_v2.md, item '+str(i)+'. Source '+m['source_locator']+'. Final target SHA256 '+H(T)+'. This is a scoped identity/coverage audit, not an independent proof or a historical-check upgrade.',outcome=m['relation']+': '+m['current_coverage']+' Boundary: '+m['scope_boundary'],record_at=at,unit_labels=m['target_labels']))
assert len(own)==32 and len({r['event_id'] for r in own})==32
tsv('own_events.tsv',own)

candidate=json.loads((O/(P+'candidate_errata.json')).read_text());assert len(candidate)==3
rooterr=D/'checks/records/paper20_root/VOL_III_D_SCHEMES_20_root_targeted_review.json'
rr=json.loads(rooterr.read_text());assert len(rr['accepted_errata'])==4
err=[]
for e in candidate:
 tag=e['tag'];file='bootstrap.tex' if tag=='06PH' else 'criteria.tex'
 if tag=='06PH':line='2016,2019';printed=r'G \times_S X';proposed=r'G \times_B X';lab='bootstrap-lemma-quotient-free-action'
 elif e['candidate_id'].endswith('first-map'):line='3204';printed=r"X' \times_{\varphi,X,a}(G\times_B X) \xrightarrow{\mathrm{pr}_1} X";proposed=r"X' \times_{\varphi,X,a}(G\times_B X) \xrightarrow{s\circ\mathrm{pr}_2} X";lab='criteria-lemma-group-quotient-algebraic'
 else:line='3209';printed=r"(G\times_B X)\times_{\mathrm{pr}_1,X,\varphi}X'";proposed=r"(G\times_B X)\times_{\mathrm{pr}_2,X,\varphi}X'";lab='criteria-lemma-group-quotient-algebraic'
 err.append(dict(tag=tag,label=lab,file='source/stacks/source/'+file,line=line,printed_text=printed,proposed_text=proposed,reason=e['defect']+' '+e['typed_witness']+' '+e['mathematical_effect'],read_at=e['pinned_location']+' ; current official '+e['current_url']+' ; records/sa23_audit/PAPER20/'+P+'candidate_errata.md ; records/paper20_root/'+rooterr.name,recorded_by=BY+'; independently adjudicated by /root',date='2026-11-30'))
tsv('staged_errata.tsv',err)

names=['INDEX_STAGING/'+n+'.tsv' for n in ['QUESTIONS','OBJECTS','ENTRIES','LINKS','CHECKS','TODO']]+['VOL_III_D_SCHEMES_inventory.tsv','CHECK_EVENTS.tsv','CROSSWALK.tsv','VOL_III_D_SCHEMES_STACKS_HOMES.tsv','STACKS_ERRATA.tsv','stacks_units/RECORDS.jsonl']
baseline={}
for n in names:
 p=D/n;b=dict(sha256=H(p))
 if p.suffix=='.tsv':
  with p.open(newline='') as f:rd=csv.DictReader(f,delimiter='\t');rs=list(rd)
  b.update(header=rd.fieldnames,rows=len(rs))
 else:b['rows']=len(p.read_text().splitlines())
 baseline[n]=b
baseline['_native_files']={str(p.relative_to(D)):H(p) for p in sorted((D/'stacks_units').rglob('*')) if p.is_file()}
assert baseline['VOL_III_D_SCHEMES_inventory.tsv']['rows']==7920
assert baseline['CROSSWALK.tsv']['rows']==272 and baseline['stacks_units/RECORDS.jsonl']['rows']==210
assert not {u['eid'] for u in units}&set(oldidx)
if args.capture_guards:save('central_input_manifest.json',baseline)
plan=dict(status='STAGED ONLY; native binding, external-event import, publication gate and root APPLY remain',recorded_at=datetime.now(timezone.utc).isoformat(),source_sha256=H(T),bibliography_sha256=H(B),pdf_sha256=H(T.with_suffix('.pdf')),printed_entries=12,native_units_added=12,source_identities=19,source_index_admissions=sorted(ids-set(oldidx)),source_inventory_admissions=0,whole_same_links=1,proper_or_strengthened_source_relations=18,settlement_links=0,partial_question_links=sum(r['kind']=='partly_settles' for r in links),historical_INDEX_associations=len(history),historical_current_events=0,current_own_events=len(own),projected_inventory=7932,projected_crosswalk=284,native_units_total=222,projected_homes=baseline['VOL_III_D_SCHEMES_STACKS_HOMES.tsv']['rows']+12,projected_errata=baseline['STACKS_ERRATA.tsv']['rows']+3,baseline_inventory_sha256=baseline['VOL_III_D_SCHEMES_inventory.tsv']['sha256'],guards_captured=(O/(P+'central_input_manifest.json')).exists(),guards_refreshed_this_run=args.capture_guards,index_metadata_sha256=H(O/(P+'index_metadata.json')),identity_review_sha256=H(O/(P+'identity_review_v2.md')),source_mapping_admission_sha256=H(D/'checks/records/paper20_root/VOL_III_D_SCHEMES_20_mapping_root_admission.json'),new_question_rows=len(newq),new_object_rows=len(newo),central_mutations=0)
plan['rigidity_metadata_addendum_sha256']=H(O/(P+'rigidity_metadata_addendum.json'))
plan['effective_identity_map_sha256']=H(O/(P+'identity_map_effective.tsv'))
plan['source_mapping_successor_sha256']=H(successor)
plan['effective_provenance_override']='Only main B: exact admitted old credit replaced by the bounded successor credit. Original V2 tagging remains unchanged.'
save('transaction_plan.json',plan);print(json.dumps(plan,indent=2))
