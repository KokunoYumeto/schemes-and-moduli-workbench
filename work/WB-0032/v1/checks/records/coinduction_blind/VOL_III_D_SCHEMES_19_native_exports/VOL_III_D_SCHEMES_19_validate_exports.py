#!/usr/bin/env python3
"""Read-only native checks; write receipts only beside this script."""
from pathlib import Path
import hashlib,json,re
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[3]
D=ROOT/'deliverables'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
units=json.loads((OUT/'VOL_III_D_SCHEMES_19_native_mapping.json').read_text())
assert len(units)==22
accepted=[json.loads(x) for x in (D/'stacks_units/RECORDS.jsonl').read_text().splitlines() if x.strip()]
assert len(accepted)==188, len(accepted)
assert not set(u['native_label'] for u in units)&set(r['label'] for r in accepted)
guard={'accepted_unit_count':188,'RECORDS_sha256':sha(D/'stacks_units/RECORDS.jsonl'),
 'STACKS_HOMES_sha256':sha(D/'VOL_III_D_SCHEMES_STACKS_HOMES.tsv'),
 'units':{r['unit_file']:sha(D/r['unit_file']) for r in accepted if r.get('unit_file')}}
guardpath=OUT/'VOL_III_D_SCHEMES_19_prior_accepted_188_guard.json'
if guardpath.exists():assert json.loads(guardpath.read_text())==guard,'pre-existing accepted cohort changed'
else:guardpath.write_text(json.dumps(guard,indent=2)+'\n')
long=[];commands=[];alllabels=[]
for u in units:
 p=OUT/u['staged_file'];text=p.read_text()
 assert sha(p)==u['unit_sha256']
 assert len(re.findall(r'\\begin\{proof\}',text))==1
 assert len(re.findall(r'\\begin\{(?:lemma|proposition|theorem|example)\}',text))==1
 for n,line in enumerate(text.splitlines(),1):
  if len(line)>80:long.append({'unit':u['native_label'],'line':n,'length':len(line),'text':line})
  if re.search(r'\\(?:begin|end|label)\{',line) and not re.fullmatch(r'\\(?:begin|end|label)\{[^}]+\}',line):
   commands.append({'unit':u['native_label'],'line':n,'text':line})
 alllabels+=re.findall(r'\\label\{([^}]+)\}',text)
assert len(alllabels)==len(set(alllabels))
assert not commands,commands[:5]
forbidden=[str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file() and p.suffix in {'.fmt','.map','.aux','.fls','.fdb_latexmk','.pdf','.out'}]
assert not forbidden,forbidden
first=(OUT/next(u['staged_file'] for u in units if u['paper_label']=='proposition-first-resolution')).read_text()
assert 'Condition \\textup{(I)} is used only in' in first
essential=(OUT/next(u['staged_file'] for u in units if u['paper_label']=='lemma-essential-image')).read_text()
assert 'bounded roof' in essential and 'injective\nreplacement' not in essential
receipt={'status':'STRUCTURAL CHECKS PASS; no claim of 22 mathematical proof checks',
 'unit_count':22,'unique_anchor_count':len(alllabels),'unique_equation_anchor_count':len(alllabels)-22,
 'unit_hashes_match_mapping':True,'one_allowed_unit_and_one_proof_environment_per_file':True,
 'environment_and_label_commands_on_own_lines':True,'lines_above_80':long,
 'native_first_resolution_conditional_I_preserved':True,'generic_essential_image_bounded_roof_present':True,
 'pre_existing_188_guard_matches':True,'central_record_and_homes_writes':False,
 'runtime_caches_or_PDFs_in_export_tree':forbidden,
 'two_fully_read_final_native_files':{u['native_label']:u['unit_sha256'] for u in units if u['paper_label'] in {'proposition-first-resolution','lemma-essential-image'}},
 'checker_sha256':sha(Path(__file__))}
(OUT/'VOL_III_D_SCHEMES_19_native_validation.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='lines_above_80'},indent=2))
print('Lines above 80:',len(long))
if long:print(json.dumps(long[:8],indent=2))
