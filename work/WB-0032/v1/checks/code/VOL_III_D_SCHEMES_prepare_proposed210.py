#!/usr/bin/env python3
"""Prepare metadata for a proposed 188+22 native integration trial.

No mathematical unit, central table, accepted188 receipt or exporter file is
written. Input records in the trial folder are assembly metadata only and do
not become central RECORDS. Proposed checks/status are not promoted.
"""
from pathlib import Path
import argparse,hashlib,json,re
BASE=Path(__file__).resolve().parents[2]
D=BASE/'deliverables'
OUT=D/'records/native_assembly/proposed210'
ACCEPTED=D/'records/native_assembly/accepted-188-a2076c43d31e'
STAGE=D/'records/coinduction_blind/VOL_III_D_SCHEMES_19_native_exports'
SUCCESSOR=D/'records/coinduction_blind/VOL_III_D_SCHEMES_19_native_successor'
OLD_HELPER=D/'checks/code/VOL_III_D_SCHEMES_native_assembly.py'
EXPECTED={
 'old_helper':'640266b4a34b61a3f6131957790bb4d5a377a026a0e21e0f73093c6dd570f1bd',
 'base_records':'a2076c43d31ed58e5a450cb838ff4e4994765163c132ce012f9abc4002fe9d10',
 'mapping':'003624868f8b8e92bf2d6baf450ccb6406513636e37f9256c2e6b4659e0a17a9',
 'manifest':'b34212123b55e167b5fc39e2fc8789fc2076cdd3de6f69658f07cf43b17c9aef',
 'receipt':'905c8243e4a97d36252a275dfb098692205fcf413c90da451a8f4ea30361771a',
 'successor_mapping':'aac4201cb44493463033fe079849edee4d7cd56efdc8a5bfa4a6d07c0f34ecfb',
 'successor_manifest':'b77073e555a31019bcc8d4264ffa1b9f0c1090c622e271b1a0e09dfb9f0c5ec7',
 'successor_receipt':'b6597ad258a1d0085e27c2e3c704da61bfb86624088c6e260281c0e879813bf6'}
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by runtime; 29–30 November2026'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rel(p):return str(p.relative_to(D))
def dump(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prepared-at',required=True);a=ap.parse_args()
    OUT.mkdir(exist_ok=True)
    mapping=STAGE/'VOL_III_D_SCHEMES_19_native_mapping.json'
    manifest=STAGE/'VOL_III_D_SCHEMES_19_native_SHA256SUMS.txt'
    receipt=STAGE/'VOL_III_D_SCHEMES_19_native_final_receipt.json'
    for p,k in [(OLD_HELPER,'old_helper'),(mapping,'mapping'),(manifest,'manifest'),(receipt,'receipt')]:assert sha(p)==EXPECTED[k],p
    guards={}
    for r in json.loads((ACCEPTED/'input_hashes.json').read_text()):
        p=D/r['path'];assert sha(p)==r['sha256'],r['path'];guards[rel(p)]=r['sha256']
    for p in sorted(ACCEPTED.rglob('*')):
        if p.is_file():guards[rel(p)]=sha(p)
    guards[rel(OLD_HELPER)]=EXPECTED['old_helper']
    payload=[]
    for line in manifest.read_text().splitlines():
        h,name=line.split(None,1);p=STAGE/name.strip().lstrip('*')
        assert p.is_relative_to(STAGE) and sha(p)==h,p
        assert p.stat().st_mode&0o222==0,('sealed payload writable',p)
        guards[rel(p)]=h;payload.append(rel(p))
    assert len(payload)==52
    guards[rel(manifest)]=EXPECTED['manifest']
    smapping=SUCCESSOR/'VOL_III_D_SCHEMES_19_successor_mapping.json'
    smanifest=SUCCESSOR/'VOL_III_D_SCHEMES_19_successor_SHA256SUMS.txt'
    sreceipt=SUCCESSOR/'VOL_III_D_SCHEMES_19_successor_final_receipt.json'
    for p,k in [(smapping,'successor_mapping'),(smanifest,'successor_manifest'),(sreceipt,'successor_receipt')]:assert sha(p)==EXPECTED[k],p
    successor_payload=[]
    for line in smanifest.read_text().splitlines():
        h,name=line.split(None,1);p=SUCCESSOR/name.strip().lstrip('*')
        assert p.is_relative_to(SUCCESSOR) and sha(p)==h,p
        assert p.stat().st_mode&0o222==0,('sealed successor writable',p)
        guards[rel(p)]=h;successor_payload.append(rel(p))
    assert len(successor_payload)==29
    guards[rel(smanifest)]=EXPECTED['successor_manifest']
    base=(D/'stacks_units/RECORDS.jsonl').read_bytes();assert hashlib.sha256(base).hexdigest()==EXPECTED['base_records']
    records=[json.loads(x) for x in base.splitlines() if x.strip()];assert len(records)==188
    (OUT/'accepted188_RECORDS_snapshot.jsonl').write_bytes(base)
    guards[rel(OUT/'accepted188_RECORDS_snapshot.jsonl')]=EXPECTED['base_records']
    maps=json.loads(smapping.read_text());assert isinstance(maps,list) and len(maps)==22
    assert sum(bool(r['successor_changed']) for r in maps)==12
    proposed=[];all_unit_files=[];paper_custom_commands=set();equation_anchors={}
    commands=r'\\(A|B|C|T|Z|Ab|Mod|Hom|Ext|RHom|Tot|Cone|colim|hocolim|holim|Rlim|id)\b'
    for r in maps:
        p=Path(r['effective_staged_path'])
        assert p.is_relative_to(STAGE) or p.is_relative_to(SUCCESSOR)
        assert sha(p)==r['unit_sha256']
        labels=re.findall(r'\\label\{([^}]+)\}',p.read_text())
        assert [x for x in labels if not x.startswith('equation-')]==[r['native_label']]
        equations=[x for x in labels if x!=r['native_label']]
        assert all(x.startswith('equation-equivariant-') for x in equations)
        equation_anchors[r['native_label']]=equations
        assert r['kind'] in {'theorem','proposition','lemma','definition','example','remark','section'}
        paper_custom_commands.update(re.findall(commands,p.read_text()))
        proposed.append({'label':r['native_label'],'kind':r['kind'],'renders':r['eid'],
          'index_eid':[],'same_as':r['same_as'],'credit':r['credit'],
          'provenance':{'assembly_input':'Immutable sealed Paper XIX native staging; see exporter mapping and final receipt.','unit_writer':'Preserved as recorded by the exporter; this assembly creates no mathematical proof.','assembly_worker':WHO},
          'uses':r['native_proof_dependencies']+r['external_proof_inputs'],
          'checks':[],'status':'PROPOSED integration input; no central acceptance or new mathematical check',
          'licence':r['licence'],'extends_chapter':r['extends_chapter'],
          'unit_file':rel(p),'proposed_canonical_unit_file':r['unit_file']})
        all_unit_files.append(rel(p))
    assert not paper_custom_commands,('Custom macros unexpectedly survived native expansion',paper_custom_commands)
    combined=records+proposed;assert len({r['label'] for r in combined})==210
    own_renders=[r.get('renders') for r in combined if isinstance(r.get('renders'),str)]
    assert len(own_renders)==len(set(own_renders)), 'A proposed render identity collides with an accepted record; report before proceeding.'
    encoded=('\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in combined)+'\n').encode()
    (OUT/'proposed_RECORDS.jsonl').write_bytes(encoded)
    guards[rel(Path(__file__).resolve())]=sha(Path(__file__).resolve())
    config={'prepared_at_utc':a.prepared_at,'status':'Proposed integration only; not central RECORDS or accepted210',
      'accepted_unit_count':188,'proposed_unit_count':22,'accepted_records_sha256':EXPECTED['base_records'],
      'accepted_records_snapshot':rel(OUT/'accepted188_RECORDS_snapshot.jsonl'),
      'proposed_records_sha256':hashlib.sha256(encoded).hexdigest(),
      'proposed_labels':[r['label'] for r in proposed],
      'paper19_equation_anchors':equation_anchors,
      'equation_anchor_policy':'For each proposed XIX unit preserve its actual sealed equation-equivariant-* labels and their explicit ownership; do not require the accepted188 equation-<whole-unit-label>- spelling. Assembly retains the strict old rule for188 and checks all global collisions.',
      'paper19_tex_path':rel(STAGE/'source_V3.tex'),
      'paper19_bib_path':rel(STAGE/'native/sites-cohomology/sites-cohomology.bib'),
      'paper19_macro_definitions':'',
      'paper19_macro_scope':'The sealed native exports expand all custom paper macros; no extra mathematical macro definition is imported. Each unit still has its own local group.',
      'stage_final_manifest_sha256':EXPECTED['manifest'],'stage_final_receipt_sha256':EXPECTED['receipt'],
      'stage_mapping_sha256':EXPECTED['mapping'],'stage_payload_hashes_verified':52,
      'effective_successor_mapping_sha256':EXPECTED['successor_mapping'],
      'successor_final_manifest_sha256':EXPECTED['successor_manifest'],
      'successor_final_receipt_sha256':EXPECTED['successor_receipt'],
      'successor_payload_hashes_verified':29,'effective_successor_override_units':12,'effective_original_units':10,
      'guards':[{'path':k,'sha256':v} for k,v in sorted(guards.items())],
      'central_mutations':False,'accepted_unit_mutations':False,'staged_unit_mutations':False,
      'new_proof_events':0,'new_same_links':0,'current_worker':WHO}
    dump(OUT/'proposal_inputs.json',config)
    for k,h in guards.items():assert sha(D/k)==h,k
    dump(OUT/'input_preparation_receipt.json',{'prepared_at_utc':a.prepared_at,
      'proposed_metadata_sha256':sha(OUT/'proposed_RECORDS.jsonl'),'config_sha256':sha(OUT/'proposal_inputs.json'),
      'accepted188_record_bytes_preserved':True,'accepted_unit_count':188,'staged_unit_count':22,
      'stage_payload_hashes_verified':52,'successor_payload_hashes_verified':29,'effective_successor_override_units':12,'effective_original_units':10,'guarded_input_paths':len(guards),
      'mathematical_unit_bytes_written':0,'central_files_written':0,
      'custom_paper_macros_remaining_in_staged_units':[],
      'status':'Ready for proposed upstream integration; no build or acceptance claimed.'})
    print(json.dumps({'records':len(combined),'proposed_records_sha256':sha(OUT/'proposed_RECORDS.jsonl'),'guards':len(guards)}))
if __name__=='__main__':main()
