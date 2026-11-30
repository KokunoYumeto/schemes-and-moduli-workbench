#!/usr/bin/env python3
"""Normalize only recorded XIX activities. Historical ten checks remain separate."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,json,re
from VOL_III_D_SCHEMES_first_paper_records import EVENT_FIELDS
W=Path(__file__).resolve().parents[2];D=W/'deliverables';O=D/'records/sa23_audit/PAPER19'
P='VOL_III_D_SCHEMES_PAPER19_';STEM='E:VOL_III_D_SCHEMES:'
BY='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed; /root/sa23_audit'
T=D/'papers/19_equivariant_cohomology/VOL_III_D_SCHEMES_19_equivariant_cohomology.tex'
N=D/'records/coinduction_blind/VOL_III_D_SCHEMES_19_native_exports'
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--extra-events',action='append',default=[]);args=ap.parse_args()
def rows(p):return list(csv.DictReader(Path(p).open(),delimiter='\t'))
def save(name,obj):(O/(P+name)).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def tsv(name,rs):
 with (O/(P+name)).open('w',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=EVENT_FIELDS+['unit_labels'],delimiter='\t',lineterminator='\n');wr.writeheader();wr.writerows(rs)
outline=rows(O/(P+'unit_outline_v3.tsv'));labels=[r['label'] for r in outline];newids={r['eid'] for r in outline}
identity=rows(O/(P+'identity_map_v3.tsv'));maps={r['source_eid']:r['target_labels'].split(' ; ') for r in identity}
own=[];external=[];sources={};normalizations=[];unresolved=set()
def bind(p):
 p=Path(p);p=p if p.is_absolute() else W/p
 assert p.is_file(),str(p)
 sources[str(p.relative_to(W))]=H(p)
 return p
def bind_locators(value):
 for item in value.split(' ; '):
  item=re.sub(r':\d+(?:[-–]\d+)?$','',item.split('#',1)[0].strip())
  p=D/item
  if p.is_file():bind(p)
  elif (W/item).is_file():bind(W/item)
  else:unresolved.add(item)
def emit(event_id,statement_id,who,typ,scope,outcome,record_at,unit_labels,date='2026-11-30',bucket=own):
 assert statement_id in newids or statement_id in maps,statement_id
 assert set(unit_labels)<=set(labels)
 assert typ in {'targeted-proof-check','independent-re-proof','computation-or-formal-certificate','used-and-rechecked','carried-without-fault','refuted','other'}
 bucket.append(dict(event_id=event_id,statement_id=statement_id,date=date,who=who,type=typ,
  scope=scope,outcome=outcome,record_at=record_at,unit_labels=' ; '.join(unit_labels)))
 bind_locators(record_at)
def record(p,i):return str(p.relative_to(D))+':'+str(i)

# Fresh source-aware checks are distinct from the source's historical checks.
p=bind(O/(P+'source_proof_checks.tsv'))
for i,r in enumerate(rows(p),2):
 bind(r['source'])
 emit('CE-VOL-III-D-19-'+r['event_id'],r['eid'],r['actor'],'targeted-proof-check',
  r['read_scope']+' Source SHA256 '+r['source_sha256']+'. Source proof only; this activity preceded the final target comparison.',
  r['finding']+' Original recorded status: '+r['status'],record(p,i),maps[r['eid']],r['event_date'])
primary_map={
 'OpenMathsEquivariant2026':['theorem-coinduction','lemma-coinduction','lemma-injectives'],
 'OpenMathsNerves2026':['lemma-contraction'],
 'OpenMathsCohomology2026':['lemma-relative-comparison','theorem-ordinary','theorem-images','theorem-actions'],
 'OpenMathsMixedHom2026':['theorem-mixed','lemma-mixed-model','proposition-mixed-bounded'],
 'Spaltenstein1988':['lemma-relative-comparison','lemma-derived-limit','lemma-mixed-model'],
 'SGA4IV':['lemma-slice-mates','theorem-actions'],
 'IllusieZheng2016-context':[]}
p=bind(O/(P+'primary_read_events.tsv'))
for i,r in enumerate(rows(p),2):
 key=r['event_id'].removeprefix('P19-PRIMARY-');ls=primary_map[key];bind(r['source'])
 emit('CE-VOL-III-D-19-'+r['event_id'],STEM+(ls[0] if ls else 'theorem-actions'),r['actor'],'other',
  'Actual primary-source reading and bounded comparison: '+r['actual_scope']+' Source SHA256 '+r['source_sha256']+'. '+r['public_url'],
  r['qualification']+' This source event does not assert a new independent proof of a printed unit.',record(p,i),ls,r['date'])
for name in ['paper_review_events_v1.tsv','delta_events_v2.tsv','delta_events_v3.tsv']:
 p=bind(O/(P+name))
 for i,r in enumerate(rows(p),2):
  eid=r['event_id'];typ='targeted-proof-check'
  if 'V1-' in eid:ls=labels
  elif eid=='P19-MAPPER-V2-DELTA':ls=['theorem-coinduction','example-point','lemma-evaluation-adjoints','lemma-derived-limit','lemma-essential-image']
  elif 'ROOF' in eid:ls=['lemma-essential-image']
  else:assert eid=='P19-MAPPER-HIKITA-CONTEXT';ls=[];typ='other'
  emit('CE-VOL-III-D-19-'+eid,STEM+(ls[0] if ls else 'theorem-actions'),r['actor'],typ,
   r['scope']+' Actual target/version SHA256 '+r['target_sha256']+'.',r['outcome'],r['record']+' ; '+record(p,i),ls,r['date'])
  if eid=='P19-MAPPER-HIKITA-CONTEXT':
   for f in ['research_cache/paper19/OpenAIHikita2026/README.md','research_cache/paper19/OpenAIHikita2026/introduction.tex']:
    if (W/f).exists():bind(W/f)

# These events are the completed comparisons, not automatically generated proof checks.
review=bind(O/(P+'identity_review_v3.md'));p=bind(O/(P+'identity_map_v3.tsv'))
for i,m in enumerate(identity,1):
 emit(f'CE-VOL-III-D-19-SCOPE-{i:02d}',m['source_eid'],BY,'targeted-proof-check',
  'Complete source statement/proof and printed V3 statement/proof comparison. Source lines '+m['source_statement_lines']+' and '+m['source_proof_lines']+'; canonical ledger '+m['canonical_ledger_lines']+'; target '+m['target_statement_at']+'. Source SHA256 '+m['source_sha256']+'; target '+m['target_sha256']+'.',
  m['relation']+': '+m['full_statement_comparison']+' '+m['scope_boundary'],str(review.relative_to(D))+' ; '+record(p,i+1),maps[m['source_eid']])
p=bind(O/(P+'stacks_full_comparisons_v3.tsv'))
emit('CE-VOL-III-D-19-STACKS-COMPARISON',STEM+'theorem-ordinary',BY,'targeted-proof-check',
 'Whole-statement/proof comparison of 27 explicitly located pinned Stacks candidates, with source contexts and conventions recorded in the table. Known inputs are separated from whole equality.',
 'No complete equal target among the 27 candidates. All 22 native same_as fields remain blank. Adjoint orientation and unbounded product/finite-diagonal scopes retained.',str(p.relative_to(D)),labels)
p=bind(O/(P+'approved_errata_v3.tsv'))
for r in rows(p):
 emit('CE-VOL-III-D-19-ERRATUM-'+r['tag'],STEM+'lemma-relative-comparison',BY,'targeted-proof-check',
  'Separate source erratum; the printed EID is an index anchor only and no printed-unit proof check or dependency is asserted. Pinned and current official source checked at '+r['pinned_locator']+'; '+r['current_url']+'. '+r['issue'],
  r['repair']+' '+r['witness']+' '+r['credit'],str(p.relative_to(D))+' ; records/paper19_root/VOL_III_D_SCHEMES_19_root_'+('erratum_08Q8_adjudication.json' if r['tag']=='08Q8' else 'errata_adjudication.json'),[])

# The failed standalone-reference check is preserved; it is not a failed theorem.
failure=O/(P+'native_initial_reference_gate.json')
if failure.exists():
 r=json.loads(bind(failure).read_text())
 emit('CE-VOL-III-D-19-MAPPER-NATIVE-REFERENCE-GATE',STEM+'theorem-mixed',BY,'other',r['actual_scope'],r['outcome'],str(failure.relative_to(D)),['theorem-mixed'])
nv=O/(P+'native_validation.json')
if nv.exists():
 r=json.loads(bind(nv).read_text());assert r['status']=='PASS'
 emit('CE-VOL-III-D-19-MAPPER-NATIVE-STRUCTURE',STEM+'theorem-coinduction',BY,'other',
  'Independent mechanical verification of the effective 22-unit successor mapping: original and successor hashes, allowed environments, unique labels, reference closure, explicit dependency references and topological order. Existing recorded local compile receipt checked; no local compile rerun or PDF visual review by this mapper.',
  'PASS. '+r['compiler_scope']+' This is a structural/export check, not 22 whole proof rereadings or a mathematical computation.',str(nv.relative_to(D)),[])

event_sources=[D/'checks/records/paper19_root/VOL_III_D_SCHEMES_19_root_actual_events.tsv',
 N/'VOL_III_D_SCHEMES_19_actual_CHECK_EVENTS.tsv']
native_root=D/'checks/records/paper19_root/VOL_III_D_SCHEMES_19_root_native_actual_events.tsv'
if native_root.exists():event_sources.append(native_root)
event_sources += [Path(x) if Path(x).is_absolute() else W/x for x in args.extra_events]
for p in event_sources:
 p=bind(p)
 for i,r in enumerate(rows(p),2):
  original=dict(r);targets=[x.strip() for x in r['statement_id'].split(';') if x.strip()]
  if all(x in newids|set(maps) for x in targets):
   anchor=targets[0];ls=[x.removeprefix(STEM) for x in targets if x in newids]
   if 'unit_labels' in r and r['unit_labels']:ls=r['unit_labels'].split(' ; ')
  else:
   assert len(targets)==1 and ('cohort' in targets[0] or r['type']=='other'),targets
   anchor=STEM+'theorem-coinduction';ls=[]
  scope=r['scope']
  if anchor!=r['statement_id']:
   scope+=' [Index anchor only; original target field: '+r['statement_id']+'. Exact multi-unit scope retained in the normalization receipt; this event is not multiplied.]'
  emit(r['event_id'],anchor,r['who'],r['type'],scope,r['outcome'],r['record_at'],ls,r['date'],external)
  normalizations.append(dict(source=str(p.relative_to(W)),logical_row=i,event_id=r['event_id'],
   original_row_sha256=hashlib.sha256(json.dumps(original,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
   original_statement_id=r['statement_id'],normalized_statement_id=anchor,unit_labels=ls,
   transformation='Single anchor plus preserved full original targets; no event split.' if anchor!=r['statement_id'] else 'Original eight event fields unchanged; explicit scoped association added.'))

all_events=own+external
assert len({r['event_id'] for r in all_events})==len(all_events)
assert not {r['event_id'] for r in all_events}&{r['event_id'] for r in rows(D/'CHECK_EVENTS.tsv')}
assert sum(r['type']=='independent-re-proof' for r in all_events)==5
assert not any(r['type']=='computation-or-formal-certificate' for r in all_events)
for name in ['source_stage_receipt.json','primary_stage_receipt.json','occurrence_receipt.json','paper_review_receipt_v1.json','delta_receipt_v2.json','delta_receipt_v3.json','index_metadata.json']:
 bind(O/(P+name))
for name in ['VOL_III_D_SCHEMES_19_root_V3_visual_and_delta_review.json','VOL_III_D_SCHEMES_19_root_source_identity_acceptance.json','VOL_III_D_SCHEMES_19_root_later_audit_acceptance.json','VOL_III_D_SCHEMES_19_root_literature_addendum.md','VOL_III_D_SCHEMES_19_root_native_initial_review.json','VOL_III_D_SCHEMES_19_root_native_delta_acceptance.json']:
 p=D/'records/paper19_root'/name
 if p.exists():bind(p)
for name in ['VOL_III_D_SCHEMES_19_native_final_receipt.json','VOL_III_D_SCHEMES_19_native_SHA256SUMS.txt']:
 bind(N/name)
for folder,stem in [('VOL_III_D_SCHEMES_19_native_successor','successor'),('VOL_III_D_SCHEMES_19_native_full_review','full_review')]:
 base=D/'records/coinduction_blind'/folder
 for suffix in ['_SHA256SUMS.txt','_final_receipt.json' if stem=='successor' else '_receipt.json']:
  p=base/('VOL_III_D_SCHEMES_19_'+stem+suffix)
  if p.exists():bind(p)
tsv('own_events.tsv',own);tsv('import_events.tsv',external)
save('event_normalization.json',dict(original_external_rows=len(external),normalized_rows=len(external),event_splits=0,
 target_field_normalizations=[x for x in normalizations if x['original_statement_id']!=x['normalized_statement_id']],all_rows=normalizations,
 historical_promotions=0,blind_original_proof_body_opened_by_mapper=False,hashing_not_proof_exposure=True))
manifest=dict(status='READY: actual recorded events only',recorded_at=datetime.now(timezone.utc).isoformat(),paper_sha256=H(T),
 own_events=len(own),external_events=len(external),total_events=len(all_events),
 types={t:sum(r['type']==t for r in all_events) for t in sorted({r['type'] for r in all_events})},
 original_statement_only_reproofs=5,historical_events_in_current_CHECK_EVENTS=0,historical_index_checks_separate=10,
 source_files=[dict(path=k,sha256=v) for k,v in sorted(sources.items())],unresolved_record_locators=sorted(unresolved),
 normalization_receipt_sha256=H(O/(P+'event_normalization.json')),own_table_sha256=H(O/(P+'own_events.tsv')),
 external_table_sha256=H(O/(P+'import_events.tsv')),central_mutations=0)
save('import_manifest.json',manifest)
print(json.dumps({k:v for k,v in manifest.items() if k not in ['source_files','unresolved_record_locators']},indent=2))
