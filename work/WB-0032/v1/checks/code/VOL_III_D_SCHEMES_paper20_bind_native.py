#!/usr/bin/env python3
"""Bind the sealed XX export, without copying it into accepted native units."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,json,re
W=Path(__file__).resolve().parents[2];D=W/'deliverables'
O=D/'records/sa23_audit/PAPER20';P='VOL_III_D_SCHEMES_PAPER20_'
N=D/'records/quotient_blind/PAPER20_NATIVE'
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--manifest',required=True);ap.add_argument('--receipt',required=True);args=ap.parse_args()
def path(s):
 p=Path(s);return p if p.is_absolute() else W/p
def rows(p):
 with Path(p).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(n,x):(O/(P+n)).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
manifest=path(args.manifest);receipt=path(args.receipt)
assert manifest.parent==N and receipt.parent==N
sealed={}
for line in manifest.read_text().splitlines():
 if not line.strip():continue
 h,n=line.split('  ',1);p=N/n
 assert p.is_file() and H(p)==h and p.stat().st_mode&0o777==0o444,n
 sealed[str(p.relative_to(W))]=h
assert manifest.stat().st_mode&0o777==0o444 and receipt.stat().st_mode&0o777==0o444
assert H(receipt)=='c1882a0665ee489aab381192c0e6eee75e6909d6f03e692fee344eae510cee96'
seal=json.loads(receipt.read_text());assert seal['native_unit_count']==12 and not seal['upstream_build_executed']
sealed[str(receipt.relative_to(W))]=H(receipt)
sealed[str(manifest.relative_to(W))]=H(manifest)
mappingpath=N/'VOL_III_D_SCHEMES_20_native_mapping.tsv'
assert str(mappingpath.relative_to(W)) in sealed
mapping=rows(mappingpath);units=json.loads((O/(P+'prepared_entries_pending_native.json')).read_text())
assert len(mapping)==len(units)==12
by={r['paper_label']:r for r in mapping};assert len(by)==12
rootpath=D/'checks/records/paper20_root/VOL_III_D_SCHEMES_20_native_root_read.json'
root=json.loads(rootpath.read_text());rootby={u['paper_label']:u for u in root['units']}
tags={}
for line in (W/'source/stacks/source/tags/tags').read_text().splitlines():
 if line and not line.startswith('#'):
  tag,label=line.split(',',1);tags[label]=tag
anchors=[];refs=set();texts={};long=[];bib_inputs=[]
for u in units:
 m=by[u['label']];p=path(m['effective_staged_path']);s=p.read_text();texts[u['label']]=s
 assert str(p.relative_to(W)) in sealed and H(p)==m['unit_sha256']==rootby[u['label']]['sha256']
 assert m['native_label']==u['native_label'] and m['unit_file']==u['unit_file']
 assert m['kind']==u['native_kind'] and m['extends_chapter']==u['proposed_extends_chapter']
 assert m['paper_tex_sha256']==u['paper_sha256'] and not m['same_as']
 assert s.count('\\begin{proof}')==s.count('\\end{proof}')==1
 assert len(re.findall(r'\\begin\{(?:theorem|lemma|proposition|example)\}',s))==1
 assert '\\label{'+u['native_label']+'}' in s
 ls=re.findall(r'\\label\{([^}]+)\}',s);rs=set(re.findall(r'\\(?:ref|eqref|autoref|pageref)\{([^}]+)\}',s))
 anchors+=ls;refs|=rs
 long += [(u['label'],i,len(x)) for i,x in enumerate(s.splitlines(),1) if len(x)>80]
 deps=[x for x in m['native_dependencies'].split(' ; ') if x]
 expected=[x.removeprefix('E:VOL_III_D_SCHEMES:') for x in u['dependencies'].split(' ; ') if x]
 assert deps==expected,(u['label'],deps,expected)
 outside=[x for x in rs if x not in {r['native_label'] for r in mapping}]
 assert set(outside)<=set(tags)
 declared=[x for x in m['stacks_dependencies'].split(' ; ') if x]
 assert set(declared)=={'stacks:'+tags[x] for x in outside}
 # Exporter consolidated_ids also includes proper source clauses. It is never
 # copied into an equality field; only the separately admitted geo-Kd identity is.
 u.update(staged_file=str(p.relative_to(W)),unit_sha256=H(p),native_status='SEALED; complete root mathematical adaptation check',native_dependencies=deps,native_external_inputs=declared,native_reference_labels=sorted(rs),native_kind=m['kind'])
assert len(anchors)==len(set(anchors))==12 and not long,long
assert refs<=set(anchors)|set(tags)
prior=set()
for p in (D/'stacks_units').rglob('*.tex'):prior.update(re.findall(r'\\label\{([^}]+)\}',p.read_text()))
assert not prior&set(anchors)
order=[x.strip() for x in (N/'VOL_III_D_SCHEMES_20_native_order.txt').read_text().splitlines() if x.strip()]
order=[Path(x).stem if '/' in x or x.endswith('.tex') else x for x in order]
assert len(order)==len(set(order))==12 and set(order)==set(anchors)
position={x:i for i,x in enumerate(order)}
for u in units:
 for dep in u['native_dependencies']:
  assert position[dep]<position[u['native_label']]
  assert '\\ref{'+dep+'}' in texts[u['label']]
for p in sorted((N/'stacks_units').rglob('*.bib')):
 text=p.read_text();keys=re.findall(r'^@\w+\s*\{([^,]+),',text,re.M)
 assert len(keys)==len(set(keys))
 dest='stacks_units/'+str(p.relative_to(N/'stacks_units'))
 bib_inputs.append(dict(path=str(p.relative_to(W)),sha256=H(p),destination=dest,keys=keys,operation='skip empty append input' if not keys else 'append only absent keys; preserve existing bytes'))
assert {k for b in bib_inputs for k in b['keys']}=={'HallRydh2019Hom','HeinlothSchmitt2010','OpenMathsQuotients2026'}
save('prepared_entries.json',units)
save('native_validation.json',dict(status='PASS',recorded_at=datetime.now(timezone.utc).isoformat(),unit_count=12,paper_sha256=units[0]['paper_sha256'],bibliography_sha256=units[0]['bibliography_sha256'],unit_sha256={u['label']:u['unit_sha256'] for u in units},unit_order=order,unique_labels=12,external_long_labels={x:tags[x] for x in sorted(refs-set(anchors))},unresolved_references=[],long_lines=[],native_bibliography_inputs=bib_inputs,native_mapping_sha256=H(mappingpath),native_manifest_path=str(manifest.relative_to(W)),native_manifest_sha256=H(manifest),native_receipt_path=str(receipt.relative_to(W)),native_receipt_sha256=H(receipt),sealed_files=sealed,root_native_acceptance_sha256=H(rootpath),compiler_scope='No local harness compiler execution claimed. The separate proposed222 Stacks Makefile trial has its own actual-build receipt and is a later publication gate.',mapper_activity='Byte/hash, allowed environments, reference closure, dependency order, citation inputs and original native preservation checks. No new mathematical proof reading, native PDF visual inspection, or compiler execution is inferred.',central_mutations=0))
print(json.dumps(dict(status='PASS',unit_count=12,labels=12,order=order,bibliography_inputs=bib_inputs,manifest_sha256=H(manifest)),indent=2))
