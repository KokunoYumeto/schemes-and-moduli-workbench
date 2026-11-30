#!/usr/bin/env python3
"""Guard the existing workbench refresher; --apply requires XX postvalidation."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,json,shutil,subprocess,sys
W=Path(__file__).resolve().parents[2];D=W/'deliverables';O=D/'records/sa23_audit/PAPER20'
P='VOL_III_D_SCHEMES_PAPER20_';WB=D/'workbench'
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args()
helper=D/'checks/code/VOL_III_D_SCHEMES_refresh_workbench.py'
meta=json.loads((WB/'PREPARED_WORKBENCH.json').read_text())
assert len(meta['versions'])==19 and sum(v['statements'] for v in meta['versions'])==272
payloads=0
for v in meta['versions']:
 d=WB/v['version'];assert H(d/'MANIFEST.sha256')==v['manifest_sha256']
 expected=set()
 for line in (d/'MANIFEST.sha256').read_text().splitlines():
  h,n=line.split('  ',1);assert n not in expected and n!='MANIFEST.sha256'
  assert not Path(n).is_absolute() and '..' not in Path(n).parts
  assert H(d/n)==h;expected.add(n);payloads+=1
 assert {str(p.relative_to(d)) for p in d.rglob('*') if p.is_file()}==expected|{'MANIFEST.sha256'}
before={str(p.relative_to(WB)):H(p) for p in sorted(WB.rglob('*')) if p.is_file()}
history_map=O/'workbench/prior19_files.json'
command=[sys.executable,str(helper),'--max-paper','20']
plan=dict(status='PREPARED ONLY; no workbench write',recorded_at=datetime.now(timezone.utc).isoformat(),command=command,helper_sha256=H(helper),old_versions=19,old_statements=272,old_payloads_verified=payloads,old_workbench_metadata_sha256=H(WB/'PREPARED_WORKBENCH.json'),prior_file_count=len(before),prior_files_manifest=str(history_map.relative_to(D)),new_expected_versions=20,new_expected_statements=284,preservation='Before refresh: full scratch snapshot and durable exact19 prior manifests/metadata. After refresh: every changed or removed old payload copied into excluded workbench history; unchanged bytes remain in the refreshed tree. Receipt gives the exact surviving location and hash of every prior file.',no_external_deposit_or_push=True)
if not args.apply:
 history_map.parent.mkdir(parents=True,exist_ok=True);history_map.write_text(json.dumps(before,indent=2)+'\n')
 plan['prior_files_manifest_sha256']=H(history_map)
 (O/(P+'workbench_refresh_plan.json')).write_text(json.dumps(plan,indent=2)+'\n')
 print(json.dumps({k:v for k,v in plan.items() if k!='prior_files'},indent=2));raise SystemExit(0)
savedplan=json.loads((O/(P+'workbench_refresh_plan.json')).read_text())
assert savedplan['helper_sha256']==H(helper) and savedplan['prior_files_manifest_sha256']==H(history_map)
assert json.loads(history_map.read_text())==before
plan['prior_files_manifest_sha256']=H(history_map)
gate=D/'checks/records/VOL_III_D_SCHEMES_20_publication_gate.json';assert json.loads(gate.read_text())['publication_gate']=='PASS'
ir=O/(P+'integration_receipt.json');integration=json.loads(ir.read_text());assert integration['status'].startswith('COMMITTED')
post=O/(P+'postintegration_validation.json');assert json.loads(post.read_text())['status']=='PASS'
for n,h in integration['output_sha256'].items():assert H(D/n)==h,n
snapshot=W/'work/paper20_workbench_before20';assert not snapshot.exists(),'Prior snapshot exists; inspect rather than overwrite.'
shutil.copytree(WB,snapshot)
for n,h in before.items():assert H(snapshot/n)==h
# The literal workbench path component excludes history from recursive packaging.
history=O/'prior19/workbench';metadata_names={'MANIFEST.sha256','PREPARED.json','OWN_FILES.tsv','STATEMENTS.tsv','CHECK_EVENTS.tsv','SOURCES.tsv','EXCLUDED.tsv','README.md','PREPARED_WORKBENCH.json'}
for n,h in before.items():
 if Path(n).name in metadata_names:
  q=history/n;q.parent.mkdir(parents=True,exist_ok=True)
  if q.exists():assert H(q)==h
  else:shutil.copyfile(snapshot/n,q)
  assert H(q)==h
(O/(P+'workbench_pre20_preservation.json')).write_text(json.dumps(plan,indent=2)+'\n')
run=subprocess.run(command,text=True,capture_output=True)
(O/(P+'workbench_refresh_stdout.txt')).write_text(run.stdout)
(O/(P+'workbench_refresh_stderr.txt')).write_text(run.stderr)
assert run.returncode==0,(run.returncode,run.stderr)
result=json.loads(run.stdout);assert result['status']=='PASS' and result['papers']==20 and result['statements']==284 and not result['skipped']
after_payloads=0
for v in result['versions']:
 d=WB/v['version'];assert H(d/'MANIFEST.sha256')==v['manifest_sha256']
 expected=set()
 for line in (d/'MANIFEST.sha256').read_text().splitlines():
  h,n=line.split('  ',1);assert n not in expected and n!='MANIFEST.sha256'
  assert not Path(n).is_absolute() and '..' not in Path(n).parts
  assert H(d/n)==h;expected.add(n);after_payloads+=1
 assert {str(p.relative_to(d)) for p in d.rglob('*') if p.is_file()}==expected|{'MANIFEST.sha256'}
preserved=[]
for n,h in before.items():
 current=WB/n;changed=not current.is_file() or H(current)!=h
 if changed or Path(n).name in metadata_names:
  q=history/n;q.parent.mkdir(parents=True,exist_ok=True)
  if not q.exists():shutil.copyfile(snapshot/n,q)
  assert H(q)==h;location=str(q.relative_to(D))
 else:assert H(current)==h;location=str(current.relative_to(D))
 if '/paper/' in n and Path(n).suffix in {'.tex','.pdf','.bib'}:assert not changed,n
 preserved.append(dict(prior_workbench_file=n,prior_sha256=h,surviving_file=location,changed_in_current_version=changed))
for n,h in integration['output_sha256'].items():assert H(D/n)==h,'Refresh modified accepted input: '+n
retained=O/'workbench/prior19_preserved_locations.json';retained.write_text(json.dumps(preserved,indent=2)+'\n')
receipt=dict(status='PASS',recorded_at=datetime.now(timezone.utc).isoformat(),papers=20,statements=284,versions=result['versions'],payload_hashes_verified=after_payloads,prior_versions=19,prior_manifest_bytes_preserved=19,prior_payloads_verified=payloads,all_prior_files_preserved=len(preserved),prior_files_preservation_record=str(retained.relative_to(D)),prior_files_preservation_record_sha256=H(retained),full_prior_scratch_snapshot=str(snapshot.relative_to(W)),durable_history_root=str(history.relative_to(D)),helper_sha256=H(helper),central_outputs_unchanged=True,prior_mathematical_paper_bytes_unchanged=True,new_proof_events=0,external_deposit_or_push=False,workbench_metadata_sha256=H(WB/'PREPARED_WORKBENCH.json'),publication_gate_sha256=H(gate),postvalidator_sha256=H(post))
(O/(P+'workbench_refresh_receipt.json')).write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k not in ['prior_files','versions']},indent=2))
