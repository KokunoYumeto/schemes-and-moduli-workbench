#!/usr/bin/env python3
"""Refresh XIX only after commit, preserving prior prepared manifests and relocation evidence."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,json,shutil,subprocess,sys
W=Path(__file__).resolve().parents[2];D=W/'deliverables';O=D/'records/sa23_audit/PAPER19'
P='VOL_III_D_SCHEMES_PAPER19_';H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args()
gate=D/'checks/records/VOL_III_D_SCHEMES_19_publication_gate.json'
assert gate.is_file() and json.loads(gate.read_text())['publication_gate']=='PASS'
receipt=O/(P+'integration_receipt.json');r=json.loads(receipt.read_text());assert r['status'].startswith('COMMITTED')
post=O/(P+'postintegration_validation.json');assert json.loads(post.read_text())['status']=='PASS'
for path,h in r['output_sha256'].items():assert H(D/path)==h,path
old=D/'workbench';oldmeta=json.loads((old/'PREPARED_WORKBENCH.json').read_text())
assert len(oldmeta['versions'])==18
assert sum(v['statements'] for v in oldmeta['versions'])==250
saved=O/'workbench_before19'
names=['PREPARED_WORKBENCH.json','STATEMENTS.tsv','README.md']
for v in oldmeta['versions']:
 for n in ['MANIFEST.sha256','OWN_FILES.tsv','STATEMENTS.tsv','PREPARED.json']:
  names.append(v['version']+'/'+n)
plan=dict(status='PREPARED ONLY',old_versions=18,old_statements=250,new_expected_versions=19,new_expected_statements=272,
 old_metadata_sha256=H(old/'PREPARED_WORKBENCH.json'),snapshots={n:H(old/n) for n in names},
 reason='Preserve exact old prepared manifests and statement/ownership projections across the nine native corollary-to-lemma relocations; completed paper source/PDF bytes are unchanged.',
 relocation_receipt='checks/records/native_assembly/corollary-normalization-9b5ab1047de3/apply_receipt.json',
 relocation_receipt_sha256=H(D/'checks/records/native_assembly/corollary-normalization-9b5ab1047de3/apply_receipt.json'))
if not args.apply:print(json.dumps(plan,indent=2));raise SystemExit(0)
saved.mkdir(parents=True,exist_ok=True)
for name,h in plan['snapshots'].items():
 target=saved/name;target.parent.mkdir(parents=True,exist_ok=True)
 if target.exists():assert H(target)==h
 else:shutil.copyfile(old/name,target)
 assert H(target)==h
(O/(P+'workbench_pre19_manifest_preservation.json')).write_text(json.dumps(plan,indent=2)+'\n')
command=[sys.executable,str(D/'checks/code/VOL_III_D_SCHEMES_refresh_workbench.py'),'--max-paper','19']
run=subprocess.run(command,text=True,capture_output=True)
(O/(P+'workbench_refresh_stdout.txt')).write_text(run.stdout)
(O/(P+'workbench_refresh_stderr.txt')).write_text(run.stderr)
assert run.returncode==0,(run.returncode,run.stderr)
result=json.loads(run.stdout);assert result['status']=='PASS' and result['papers']==19 and result['statements']==272
assert not result['skipped']
payloads=0
for v in result['versions']:
 root=old/v['version'];assert H(root/'MANIFEST.sha256')==v['manifest_sha256']
 for line in (root/'MANIFEST.sha256').read_text().splitlines():
  digest,name=line.split('  ',1);assert H(root/name)==digest,(v['paper'],name);payloads+=1
for name,h in plan['snapshots'].items():assert H(saved/name)==h
for path,h in r['output_sha256'].items():assert H(D/path)==h,'Refresh changed central file: '+path
result.update(recorded_at=datetime.now(timezone.utc).isoformat(),old_manifest_snapshots_retained=len(plan['snapshots']),
 old_snapshot_root=str(saved.relative_to(D)),payload_hashes_verified=payloads,central_outputs_unchanged=True,
 paper_input_changes=0,external_deposit_or_push=False,mathematical_computation=False)
(O/(P+'workbench_refresh_receipt.json')).write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
