#!/usr/bin/env python3
"""Prepare XIX guarded inputs and exact source/native projections; no central writes."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,json,re
W=Path(__file__).resolve().parents[2];D=W/'deliverables';O=D/'records/sa23_audit/PAPER19'
P='VOL_III_D_SCHEMES_PAPER19_';STEM='E:VOL_III_D_SCHEMES:'
N=D/'records/coinduction_blind/VOL_III_D_SCHEMES_19_native_exports'
S=D/'records/coinduction_blind/VOL_III_D_SCHEMES_19_native_successor'
T=D/'papers/19_equivariant_cohomology/VOL_III_D_SCHEMES_19_equivariant_cohomology.tex'
B=T.with_name('VOL_III_D_SCHEMES_19_references.bib')
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--capture-guards',action='store_true');args=ap.parse_args()
def rows(p):
 with Path(p).open(newline='') as f:
  rd=csv.DictReader(f,delimiter='\t');rs=list(rd)
  assert all(None not in r and all(v is not None for v in r.values()) for r in rs),p
  return rs
def save(name,obj):(O/(P+name)).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def tsv(name,rs,fields=None):
 with (O/(P+name)).open('w',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=fields or list(rs[0]),delimiter='\t',lineterminator='\n');wr.writeheader();wr.writerows(rs)
assert H(T)=='f69fa49d2171bd4457001b45a4821950c5a0cdd42b67a8cea4962afc59528471'
assert H(B)=='85662ccea791abdde3acee005087272b43106576abbd28b8d0067b66645aff93'
identity=rows(O/(P+'identity_map_v3.tsv'));outline=rows(O/(P+'unit_outline_v3.tsv'))
mp=S/'VOL_III_D_SCHEMES_19_successor_mapping.json'
nr=json.loads(mp.read_text())
original={r['paper_label']:r for r in json.loads((N/'VOL_III_D_SCHEMES_19_native_mapping.json').read_text())}
classification=json.loads((O/(P+'index_metadata.json')).read_text())
acceptance=json.loads((D/'checks/records/paper19_root/VOL_III_D_SCHEMES_19_root_native_delta_acceptance.json').read_text())
accepted={r['paper_label']:r for r in acceptance['units']}
assert acceptance['mathematical_and_standalone_native_review']=='PASS'
native={r['paper_label']:r for r in nr};by={r['label']:r for r in outline}
assert len(identity)==12 and len(native)==len(outline)==22 and set(native)==set(by)
whole={r['source_eid']:r['proposed_whole_same_target'] for r in identity if r['proposed_whole_same_target']}
assert len(whole)==7
native_to_paper={r['native_label']:r['paper_label'] for r in nr}
units=[]
for u in outline:
 l=u['label'];n=native[l];path=Path(n['effective_staged_path']);assert path.is_file()
 op=Path(n['original_staged_path'])
 assert H(op)==n['original_unit_sha256']==original[l]['unit_sha256']
 assert H(path)==accepted[l]['sha256'] and H(op)==accepted[l]['original_sha256']
 assert n['native_label']==u['native_label'] and n['paper_sha256']==H(T) and n['bibliography_sha256']==H(B)
 assert H(path)==n['unit_sha256']
 assert not n['same_as'] and n['whole_stacks_relation']=='none' and not n['permanent_tag']
 c=classification['per_entry'][u['eid']]
 all_deps=list(dict.fromkeys(list(filter(None,u['dependencies'].split(' ; ')))+[native_to_paper[d] for d in n['native_proof_dependencies']]))
 z=dict(u);z.update(paper_sha256=H(T),unit_sha256=H(path),staged_file=str(path.relative_to(W)),
  original_staged_file=str(op.relative_to(W)),original_unit_sha256=H(op),native_successor_changed=n['successor_changed'],
  same_as=' ; '.join(e for e,t in whole.items() if t==l),questions=c['questions'],objects=c['objects'],index_kind=c['index_kind'],
  dependencies=' ; '.join(STEM+d for d in all_deps),
  native_dependencies=n['native_proof_dependencies'],native_external_inputs=n['external_proof_inputs'],
  native_contextual_pointers=n['contextual_unit_pointers'],stacks_relation='none',
  native_writer='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed; /root/coinduction_blind, later source-aware export',
  native_statement_at=n['statement_at'],native_proof_at=n['proof_at'])
 z['proof_at']=z['proof_at'].replace('verification inside example; native split required',
  'verification inside paper example; separate native proof environment')
 units.append(z)
save('prepared_entries.json',units)
native_projection=[]
for n in nr:
 z=dict(n)
 for key in ['staged_file','original_staged_path','effective_staged_path']:
  z[key]=str(Path(z[key]).relative_to(W))
 native_projection.append(z)
save('prepared_native_units.json',native_projection)
links=[]
for u in units:
 for old in filter(None,u['same_as'].split(' ; ')):
  m=next(r for r in identity if r['source_eid']==old)
  links.append(dict(a=u['eid'],kind='same',b=old,map=m['full_statement_comparison']+' '+m['scope_boundary']))
 for dep in filter(None,u['dependencies'].split(' ; ')):
  links.append(dict(a=u['eid'],kind='rests_on',b=dep,map=u['dependency_qualification']+' The union includes actual proof dependencies in the accepted standalone export; contextual pointers are excluded.'))
assert sum(r['kind']=='same' for r in links)==7
adj={u['eid']:[] for u in units}
for r in links:
 assert r['a']!=r['b']
 if r['kind']=='rests_on':assert r['b'] in adj;adj[r['a']].append(r['b'])
def visit(x,path):
 assert x not in path,('proof dependency cycle',x,path)
 for y in adj[x]:visit(y,path+[x])
for x in adj:visit(x,[])
save('planned_links.json',links)

# The old ten checks are source events, not this run's proof activities.
sourceids={r['source_eid'] for r in identity};old=rows(D/'INDEX_STAGING/CHECKS.tsv')
selected=[(i,r) for i,r in enumerate(rows(W/'source/RESULTS_LEDGER_20261128/tables/CHECKS.tsv'),2) if r['eid'] in sourceids]
assert len(selected)==10
keys=('eid','date','who','type','scope');full=('eid','date','who','type','record_at','found')
seen={tuple(r[k] for k in keys) for r in old};represented={tuple(r[k] for k in full) for r in old}
history=[];normal=[]
for i,r in selected:
 if tuple(r[k] for k in full) in represented:continue
 z=dict(r);collision=tuple(z[k] for k in keys) in seen
 if collision:z['scope']+=' [Historical source event: '+r['record_at']+'; source catalog row '+str(i)+']'
 assert tuple(z[k] for k in keys) not in seen
 seen.add(tuple(z[k] for k in keys));represented.add(tuple(r[k] for k in full));history.append(z)
 normal.append(dict(source_catalog_record=i,eid=r['eid'],original_event_at=r['record_at'],
  original_row_sha256=hashlib.sha256(json.dumps(r,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
  scope_disambiguated=collision,transformation='Exact original locator appended only to distinguish a legacy collision.' if collision else 'No change to original event fields.'))
tsv('historical_index_checks.tsv',history,fields=list(selected[0][1]))
save('historical_collision_receipt.json',dict(selected_positive_events=10,negative_events_already_in_18=3,
 events_to_add=len(history),scope_disambiguations=sum(r['scope_disambiguated'] for r in normal),normalizations=normal,
 historical_promotions=0,missing_historical_events=['E:OQ1022_Q28:prop-4.2','E:OQ1022_Q28:lem-6.1'],
 unavailable_original_referee_report_body=True,central_mutations=0))

registry={r['tag']:r for r in rows(W/'source/stacks/STACKS_UNITS.tsv')}
err=rows(O/(P+'approved_errata_v3.tsv'));assert len(err)==3
centralerr=[]
for e in err:
 tag=e['tag'];r=registry[tag]
 if tag=='064C':
  line='6844–6845';printed=r'Both occurrences of \text{Comp}^{+}(\mathcal A)';proposed=r'Both occurrences of \text{Comp}^{-}(\mathcal A)'
 elif tag=='013R':
  line='6326–6338';printed='The repeated d^(n−1)h^(n−1) terms and the alpha^(n−1) in the first expansion.';proposed=e['repair']
 else:
  line='10220;10224–10225';printed=r"L\pi_!\circ Lh^*=Lf^*\circ L\pi'_!; both functors are right adjoints.";proposed=r"L\pi'_!\circ Lh^*\cong Lf^*\circ L\pi_!; both are LEFT adjoint to h_*\pi'^*=\pi^*f_*."
 centralerr.append(dict(tag=tag,label=r['label'],file='source/stacks/source/'+('sites-cohomology.tex' if tag=='08Q8' else 'derived.tex'),line=line,
  printed_text=printed,proposed_text=proposed,reason=e['issue']+' '+e['witness']+' Credit: '+e['credit'],
  read_at=e['pinned_locator']+' ; current official '+e['current_url']+' ; records/sa23_audit/PAPER19/'+P+'approved_errata_v3.tsv ; records/paper19_root/VOL_III_D_SCHEMES_19_root_'+('erratum_08Q8_adjudication.json' if tag=='08Q8' else 'errata_adjudication.json'),
  recorded_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed; mapper /root/sa23_audit, independently adjudicated by /root',date='2026-11-30'))
tsv('staged_errata.tsv',centralerr)
guard_names=['INDEX_STAGING/'+x+'.tsv' for x in ['QUESTIONS','OBJECTS','ENTRIES','LINKS','CHECKS','TODO']]
guard_names+=['VOL_III_D_SCHEMES_inventory.tsv','CHECK_EVENTS.tsv','CROSSWALK.tsv','VOL_III_D_SCHEMES_STACKS_HOMES.tsv','STACKS_ERRATA.tsv','stacks_units/RECORDS.jsonl']
baseline={}
for name in guard_names:
 p=D/name;b=dict(sha256=H(p))
 if p.suffix=='.tsv':
  with p.open(newline='') as f:rd=csv.DictReader(f,delimiter='\t');rs=list(rd)
  b.update(header=rd.fieldnames,rows=len(rs))
 else:b['rows']=len(p.read_text().splitlines())
 baseline[name]=b
baseline['_native_files']={str(p.relative_to(D)):H(p) for p in sorted((D/'stacks_units').rglob('*')) if p.is_file()}
assert sourceids<={r['item_id'] for r in rows(D/'VOL_III_D_SCHEMES_inventory.tsv')}
oldentries={r['eid'] for r in rows(D/'INDEX_STAGING/ENTRIES.tsv')};assert not {u['eid'] for u in units}&oldentries
if args.capture_guards:
 assert baseline['VOL_III_D_SCHEMES_inventory.tsv']['sha256']=='09b30a67b67ffc6731d1846a177075b0a8f239100292cc2187d1fdf559080f99'
 save('central_input_manifest.json',baseline)
plan=dict(status='STAGED ONLY; native final checks, actual-event import, publication gate and root APPLY still required',
 recorded_at=datetime.now(timezone.utc).isoformat(),source_sha256=H(T),bibliography_sha256=H(B),pdf_sha256=H(T.with_suffix('.pdf')),
 printed_entries=22,native_units_added=22,source_identities=12,unnumbered_scopes=6,whole_same_links=7,
 proper_source_relations=5,settlement_links=0,existing_questions=classification['area_qids']+['Q:oq-q28'],source_inventory_admissions=0,
 index_metadata_sha256=H(O/(P+'index_metadata.json')),new_question_rows=len(classification['question_rows']),new_object_rows=len(classification['object_rows']),
 source_index_admissions=sorted(sourceids-oldentries),historical_checks_to_add=len(history),historical_promotions=0,
 native_units_total=baseline['stacks_units/RECORDS.jsonl']['rows']+22,
 projected_inventory=baseline['VOL_III_D_SCHEMES_inventory.tsv']['rows']+22,
 projected_crosswalk=baseline['CROSSWALK.tsv']['rows']+22,
 projected_homes=baseline['VOL_III_D_SCHEMES_STACKS_HOMES.tsv']['rows']+22,
 projected_errata=baseline['STACKS_ERRATA.tsv']['rows']+3,
 baseline_inventory_sha256=baseline['VOL_III_D_SCHEMES_inventory.tsv']['sha256'],guards_captured=(O/(P+'central_input_manifest.json')).is_file(),guards_refreshed_this_run=args.capture_guards,
 identity_review_sha256=H(O/(P+'identity_review_v3.md')),native_mapping_sha256=H(mp),
 original_native_mapping_sha256=H(N/'VOL_III_D_SCHEMES_19_native_mapping.json'),
 native_original_receipt_sha256=H(N/'VOL_III_D_SCHEMES_19_native_final_receipt.json'),
 native_root_delta_acceptance_sha256=H(D/'checks/records/paper19_root/VOL_III_D_SCHEMES_19_root_native_delta_acceptance.json'),
 own_math_computation=False,central_mutations=0)
save('transaction_plan.json',plan)
print(json.dumps(plan,ensure_ascii=False,indent=2))
