#!/usr/bin/env python3
"""Citation-visible successor of the accepted210 plus proposedXX12 trial.

No accepted unit, central record or attached source is ever written. `assemble`
creates only original extension text and bounded audit metadata. `build` writes
scratch only. `collect` publishes its bounded result, without upstream files,
source extracts or an unreviewed PDF. No mathematical check or tag is created.
"""
from __future__ import annotations
import argparse, collections, datetime, hashlib, heapq, json, os, re
import shutil, subprocess, sys
from pathlib import Path

BASE=Path(__file__).resolve().parents[2]
D=BASE/'deliverables'; U=D/'stacks_units'; S=BASE/'source/stacks/source'
OUT=D/'records/native_assembly/proposed222_visible_refs'; WORK=BASE/'work/native_assembly/proposed222_visible_refs'
INPUTS=D/'records/native_assembly/proposed222'
INITIAL=INPUTS/'proposed-222-dbe9635896a3-ef5e8a20'
INITIAL_RECEIPT_SHA='049ee54c393bd3c500d3d3d3b1cf0675362bbfae6f704b634ca2975f6a4233a9'
VISIBLE_REFERENCES={'proposition-torsor-cocycles','proposition-proper-bundle-stack','proposition-curve-bundle-stack'}
REFERENCE_DISPLAY=r'''% Display this proposed unit's existing reference field locally.
\renewenvironment{reference}
  {\par\smallskip\begingroup\normalfont\small\noindent\textbf{Reference.}\ }
  {\par\endgroup\smallskip}
'''
OLD_HELPER=D/'checks/code/VOL_III_D_SCHEMES_native_assembly_proposed210.py'
OLD_HELPER_SHA='38e33fcc5cd4dd2efd61f2cf379e8c5f8877b1d2435b9fa4a2ddec6ce77f6810'
CHAPTER='vol-iii-d-schemes'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by runtime; 29–30 November2026'
ALIASES={'trace-proposition-frobenius-nonpositive':'proposition-frobenius-nonpositive'}
SELF_CONTEXT={'theorem-noetherian-adic-cohen-lifting':'The sentence identifies the extension automorphisms with the conclusion of the same theorem; it does not invoke that theorem as a premise.'}
ALLOWED_NATIVE={'definition','lemma','proposition','theorem','example','remark','section'}
P18='papers/18_derived_adjoints/VOL_III_D_SCHEMES_18_derived_adjoints.tex'
# Local notation of the accepted XVIII preamble, lines 28--48. Definitions are
# scoped to each sites-cohomology unit, so earlier homes keep their notation.
P18_MACROS=r'''\def\A{\mathcal A}
\def\B{\mathcal B}
\def\C{\mathcal C}
\def\Z{\mathbf Z}
\def\Q{\mathbf Q}
\def\Ab{\mathbf{Ab}}
\def\Set{\mathbf{Set}}
\def\Mod{\operatorname{Mod}}
\def\Hom{\operatorname{Hom}}
\def\Ext{\operatorname{Ext}}
\def\RHom{R\operatorname{Hom}}
\def\Tot{\operatorname{Tot}}
\def\Cone{\operatorname{Cone}}
\def\colim{\operatorname*{colim}}
\def\Lan{\operatorname{Lan}}
\def\Ran{\operatorname{Ran}}
\def\ner{\operatorname{ner}}
\def\ind{\operatorname{ind}}
\def\id{\operatorname{id}}
\def\sk{\operatorname{sk}}
'''

def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(data): return hashlib.sha256(data).hexdigest()
def digest(p): return sha(p.read_bytes())
def dump(p,v): p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def texread(p): return p.read_bytes().decode('utf-8')
def stems_and_span(raw):
    m=re.search(r'^LIJST\s*=\s*(.*?)(?=\r?\n\r?\n)',raw,re.S|re.M)
    assert m, 'Pinned Makefile LIJST not found'
    return m.group(1).replace('\\\r\n',' ').replace('\\\n',' ').split(),m.span()
def bib_entries(raw):
    i=0; out={}
    while True:
        m=re.search(r'@([A-Za-z]+)\s*\{\s*([^,]+),',raw[i:])
        if not m: break
        start=i+m.start(); pos=i+m.end(); depth=1
        while depth and pos<len(raw):
            if raw[pos]=='{' and raw[pos-1]!='\\': depth+=1
            elif raw[pos]=='}' and raw[pos-1]!='\\': depth-=1
            pos+=1
        assert depth==0
        key=m.group(2).strip(); assert key not in out,key
        out[key]=raw[start:pos]; i=pos
    return out

def guard_initial_trial():
    receipt=INITIAL/'initial_completion_receipt.json'
    assert digest(receipt)==INITIAL_RECEIPT_SHA
    entries=json.loads(receipt.read_text())['artifacts']
    for item in entries:assert digest(D/item['path'])==item['sha256'],item['path']
    return len(entries)

def assemble():
    initial_count=guard_initial_trial()
    assert digest(OLD_HELPER)==OLD_HELPER_SHA
    config=json.loads((INPUTS/'proposal_inputs.json').read_text())
    assert config['accepted_unit_count']==210 and config['proposed_unit_count']==12
    for g in config['guards']: assert digest(D/g['path'])==g['sha256'],g['path']
    for item in config['pinned_source_hashes']:
        assert digest(S/item['path'])==item['sha256'],item['path']
        assert (S/item['path']).stat().st_size==item['bytes'],item['path']
    record_path=INPUTS/'proposed_RECORDS.jsonl'
    records_bytes=record_path.read_bytes()
    assert sha(records_bytes)==config['proposed_records_sha256']
    proposed=set(config['proposed_labels']);assert len(proposed)==12
    accepted19=set(config['accepted_paper19_labels']);assert len(accepted19)==22
    p20_macros=config['paper20_macro_definitions']
    p20_source=config['paper20_tex_path']
    records=[json.loads(x) for x in records_bytes.splitlines() if x.strip()]
    by={r['label']:r for r in records if r.get('unit_file')}
    assert len(by)==len(records), 'This assembler expects a native file for each input record'
    assert all(r['kind'] in ALLOWED_NATIVE for r in records), 'Resolve the nine-corollary native-format gate before a new final assembly.'
    assert len(by)==222 and proposed<=by.keys() and accepted19<=by.keys()
    assert not proposed & accepted19
    assert VISIBLE_REFERENCES<=proposed
    snapshot=f'proposed-{len(by)}-{sha(records_bytes)[:12]}-{digest(Path(__file__))[:8]}'
    dest=OUT/snapshot; work=WORK/snapshot
    if dest.exists():
        prior=json.loads((dest/'assembly.json').read_text())
        assert prior['input_records_sha256']==sha(records_bytes)
        for item in json.loads((dest/'input_hashes.json').read_text()):
            assert digest(D/item['path'])==item['sha256'],item['path']
        return snapshot  # Read-only idempotence; preserve the recorded event.
    dest.mkdir(parents=True,exist_ok=False);work.mkdir(parents=True,exist_ok=True)
    rawmake=texread(S/'Makefile');stems,_=stems_and_span(rawmake)
    tags={x.split(',',1)[1]:x.split(',',1)[0] for x in texread(S/'tags/tags').splitlines() if ',' in x}
    units={};inputs=[{'path':str(record_path.relative_to(D)),'sha256':sha(records_bytes),'bytes':len(records_bytes)}, {'path':str((INPUTS/'proposal_inputs.json').relative_to(D)),'sha256':digest(INPUTS/'proposal_inputs.json'),'bytes':(INPUTS/'proposal_inputs.json').stat().st_size}]
    bib_scope={r['label']:(r['extends_chapter']+'-paper20' if r['label'] in proposed else (r['extends_chapter']+'-paper19' if r['label'] in accepted19 else r['extends_chapter'])) for r in records}
    bib_sources={}
    bibliography={};homes=sorted({r['extends_chapter'] for r in records})
    for home in homes:
        assert home in stems,home
        p=U/home/(home+'.bib')
        if p.exists():
            b=p.read_bytes();bibliography[home]=bib_entries(b.decode());bib_sources[home]=str(p.relative_to(D))
            inputs.append({'path':str(p.relative_to(D)),'sha256':sha(b),'bytes':len(b)})
        else:
            bibliography[home]={}  # Valid only if no unit in this home cites a key.
    bibliography['sites-cohomology-paper19']=bib_entries(texread(D/config['accepted_paper19_bib_path']))
    bp=D/config['accepted_paper19_bib_path'];bib_sources['sites-cohomology-paper19']=str(bp.relative_to(D))
    inputs.append({'path':str(bp.relative_to(D)),'sha256':digest(bp),'bytes':bp.stat().st_size})
    for home,path in sorted(config['paper20_bibliographies'].items()):
        bp=D/path;scope=home+'-paper20';bibliography[scope]=bib_entries(texread(bp));bib_sources[scope]=path
        inputs.append({'path':path,'sha256':digest(bp),'bytes':bp.stat().st_size})
    pp=D/p20_source;inputs.append({'path':p20_source,'sha256':digest(pp),'bytes':pp.stat().st_size,'scope':'Hash-bound Paper XX input; mathematical bodies are immutable staged native units.'})
    for p in sorted(U.glob('*UNIT_ORDER.txt')):
        inputs.append({'path':str(p.relative_to(D)),'sha256':digest(p),'bytes':p.stat().st_size})
    if 'sites-cohomology' in homes:
        p=D/P18;inputs.append({'path':P18,'sha256':digest(p),'bytes':p.stat().st_size,'scope':'Notation preamble only, lines 28--48; mathematical unit bodies come from their own immutable files.'})
        preamble=texread(p).split('\\begin{document}',1)[0]
        for m in re.finditer(r'\\def(\\[A-Za-z]+)\{([^\n]*)\}',P18_MACROS):
            assert '\\newcommand{'+m.group(1)+'}{'+m.group(2)+'}' in preamble,m.group(1)
    anchors={}
    for label,r in by.items():
        p=D/r['unit_file'];b=p.read_bytes();s=b.decode();units[label]=b
        labels=re.findall(r'\\label\{([^}]+)\}',s)
        assert [x for x in labels if not x.startswith('equation-')]==[label],label
        if label in accepted19:
            assert [x for x in labels if x!=label]==config['accepted_paper19_equation_anchors'][label],label
        if label in proposed:
            assert [x for x in labels if x!=label]==config['paper20_equation_anchors'][label],label
        for x in labels:
            if label in accepted19:
                assert x==label or (x in config['accepted_paper19_equation_anchors'][label] and x.startswith('equation-equivariant-')),x
            else:
                assert x==label or x.startswith('equation-'+label+'-'),x
            assert x not in anchors,x
            anchors[x]=label
        inputs.append({'path':r['unit_file'],'sha256':sha(b),'bytes':len(b)})
    refs=[];deps={label:set() for label in by};citation_keys=set();upstream_homes=set();unknown=[]
    for label,r in by.items():
        s=units[label].decode()
        proof_spans=[m.span(1) for m in re.finditer(r'\\begin\{proof\}(.*?)\\end\{proof\}',s,re.S)]
        for m in re.finditer(r'\\(?:eq)?ref\{([^}]+)\}',s):
            raw=m.group(1);target=ALIASES.get(raw,raw)
            inproof=any(a<=m.start()<z for a,z in proof_spans)
            row={'unit':label,'source_reference':raw,'target':target,'line':s[:m.start()].count('\n')+1,'in_proof_environment':inproof}
            if target in by:
                if target==label:
                    assert label in SELF_CONTEXT,('unclassified self reference',label)
                    row['classification']='contextual self-pointer; no ordering edge';row['reason']=SELF_CONTEXT[label]
                elif inproof:
                    deps[label].add(target)
                    row['classification']='native proof-environment reference; conservative ordering constraint, not a certified logical dependency'
                else: row['classification']='native statement/context reference; no proof dependency inferred'
            elif target in anchors:
                owner=anchors[target];row['anchor_owner']=owner
                if owner==label:
                    row['classification']='local equation anchor; no inter-unit ordering edge'
                elif inproof:
                    deps[label].add(owner)
                    row['classification']='equation in another native unit; conservative owner-order constraint, not certified logical dependency'
                else:
                    row['classification']='contextual equation reference in another native unit; no proof dependency inferred'
            elif raw in tags:
                matches=[name for name in stems if raw.startswith(name+'-')];assert matches,raw
                home=max(matches,key=len);upstream_homes.add(home)
                row.update(classification='accepted pinned-source label reference; label existence checked only',stacks_tag=tags[raw],upstream_chapter=home)
            else:
                unknown.append(row);row['classification']='unresolved reference'
            refs.append(row)
        for m in re.finditer(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',s):
            for key in m.group(1).split(','):
                key=key.strip();assert key in bibliography[bib_scope[label]],(label,key)
                citation_keys.add((bib_scope[label],key))
    assert not unknown,unknown
    # Stable global order: all non-self proof-environment citations precede use.
    # Contextual references outside proofs deliberately impose no DAG edges.
    index={r['label']:i for i,r in enumerate(records)};pending={k:set(v) for k,v in deps.items()}
    queue=[(index[k],k) for k in by if not pending[k]];heapq.heapify(queue);ordered=[]
    while queue:
        _,label=heapq.heappop(queue);ordered.append(label)
        for other in by:
            if label in pending[other]:
                pending[other].remove(label)
                if not pending[other]:heapq.heappush(queue,(index[other],other))
    assert len(ordered)==len(by),('Reference cycle requires contextual review',{k:sorted(v) for k,v in pending.items() if v})
    anchor=max(upstream_homes|set(homes),key=stems.index)
    bibliography_parts=['% Original accepted volume bibliography, namespaced by native home.\n% Historical verification fields are retained as data, not new checks.\n']
    bibliography_map=[]
    for home,key in sorted(citation_keys):
        entry=bibliography[home][key];new=home+'--'+key
        adapted=re.sub(r'(@[A-Za-z]+\s*\{\s*)'+re.escape(key)+r'(?=\s*,)',lambda m:m.group(1)+new,entry,count=1)
        assert adapted!=entry
        bibliography_parts.append(adapted+'\n\n')
        bibliography_map.append({'home':home,'original_key':key,'assembly_key':new,'entry_sha256':sha(entry.encode()),'adapted_entry_sha256':sha(adapted.encode()),'source_file':bib_sources[home]})
    bib=''.join(bibliography_parts).encode();(dest/(CHAPTER+'.bib')).write_bytes(bib)
    header=r'''% Original AI-written volume extension and assembly wrapper; CC0-1.0.
% The 210 accepted and 12 staged XX mathematical unit bytes are unchanged.
% This is proposed integration verification, not acceptance of 222 units.
% No upstream statement or proof is copied and no permanent tag is minted.
\input{preamble}
\usepackage{amssymb,mathrsfs}
% Native kinds have passed the explicit allowed-environment gate.
% Numeric AMS bibliography labels avoid truncating a protected accented name.
% Unique PDF destinations remain local to this authored extension.
\hypersetup{hypertexnames=false}
% Modest centred width increase: the pinned 30pc body becomes 392pt.
\addtolength{\textwidth}{32pt}
\addtolength{\oddsidemargin}{-16pt}
\addtolength{\evensidemargin}{-16pt}
\setlength{\emergencystretch}{2em}
\makeatletter
\let\VOLoriginalcite\cite
\newcommand{\VOLciteprefix}{}
\renewcommand{\cite}[2][]{%
  \begingroup
  \def\VOLkeys{}%
  \@for\VOLkey:=#2\do{%
    \ifx\VOLkeys\@empty
      \edef\VOLkeys{\VOLciteprefix--\VOLkey}%
    \else
      \edef\VOLkeys{\VOLkeys,\VOLciteprefix--\VOLkey}%
    \fi}%
  \if\relax\detokenize{#1}\relax
    \VOLoriginalcite{\VOLkeys}%
  \else
    \VOLoriginalcite[#1]{\VOLkeys}%
  \fi
  \endgroup}
\newcommand{\VOLrefalias}[2]{%
  \@ifundefined{r@#2}{}{%
    \expandafter\let\expandafter\VOLtmp\csname r@#2\endcsname
    \expandafter\let\csname r@#1\endcsname\VOLtmp}}
\AtBeginDocument{%
  \VOLrefalias{trace-proposition-frobenius-nonpositive}%
    {proposition-frobenius-nonpositive}}
\makeatother
\begin{document}
\title{AI Extension: Schemes and Commutative Algebra, Volume III.D}
\maketitle
\phantomsection
\label{section-phantom}
\tableofcontents
\section{Accepted units and proposed XX additions}
\label{section-accepted-units}
\noindent
This original AI-written trial assembles 210 accepted native units and 12
staged Paper XX units of Volume III.D. It is integration verification of
the proposed additions; it does not declare those additions accepted. The unit records retain their individual source-chapter homes,
authorship, provenance, proof checks and unresolved historical qualifications.
The order makes native proof references backward, apart from an explicitly
identified self-pointer to a theorem's own conclusion. Assembly adds no
mathematical statement or proof check. Bibliography keys are namespaced by
native home to retain the separate historical citation records.

'''
    pieces=[header.encode()];unit_map=[]
    for n,label in enumerate(ordered,1):
        r=by[label];b=units[label]
        pieces.append((f'\n% Input unit {n}: {label}\n% Native home: {r["extends_chapter"]}; SHA256 {sha(b)}\n\\begingroup\n\\renewcommand{{\\VOLciteprefix}}{{{bib_scope[label]}}}\n').encode())
        if label in VISIBLE_REFERENCES:pieces.append(REFERENCE_DISPLAY.encode())
        if label in proposed:pieces.append(p20_macros.encode())
        elif label not in accepted19 and r['extends_chapter']=='sites-cohomology':pieces.append(P18_MACROS.encode())
        first=sum(x.count(b'\n') for x in pieces)+1
        byte_start=sum(map(len,pieces));pieces.append(b)
        last=sum(x.count(b'\n') for x in pieces)+(0 if b.endswith(b'\n') else 1)
        if not b.endswith(b'\n'):pieces.append(b'\n')
        pieces.append(b'\\endgroup\n')
        unit_map.append({'order':n,'label':label,'extends_chapter':r['extends_chapter'],'unit_file':r['unit_file'],'unit_sha256':sha(b),'assembly_first_line':first,'assembly_last_line':last,'byte_start_inclusive':byte_start,'byte_stop_exclusive':byte_start+len(b),'unit_bytes':len(b),'mathematical_bytes_unchanged':True})
    pieces.append(('\n\\input{chapters}\n\\bibliography{'+CHAPTER+'}\n\\bibliographystyle{amsplain}\n\\end{document}\n').encode())
    chapter=b''.join(pieces);(dest/(CHAPTER+'.tex')).write_bytes(chapter)
    assert record_path.read_bytes()==records_bytes,'Proposed record snapshot changed during assembly.'
    for g in config['guards']: assert digest(D/g['path'])==g['sha256'],g['path']
    assert digest(OLD_HELPER)==OLD_HELPER_SHA
    for item in inputs:assert digest(D/item['path'])==item['sha256'],item['path']
    source_files=[{'path':str(p.relative_to(S)),'sha256':digest(p),'bytes':p.stat().st_size} for p in sorted(S.rglob('*')) if p.is_file()]
    report={'snapshot':snapshot,'assembled_at_utc':now(),'units':len(by),'native_homes':dict(collections.Counter(r['extends_chapter'] for r in records)),
      'chapter':CHAPTER,'registration_after':anchor,'pinned_source':'a04446e','upstream_chapter_count':len(stems),
      'upstream_reference_chapters':sorted(upstream_homes,key=stems.index),'native_proof_reference_occurrences':sum(x['in_proof_environment'] and x['target'] in by for x in refs),
      'primary_native_labels':len(by),'secondary_equation_anchors':len(anchors)-len(by),'local_equation_reference_occurrences':sum(x['classification']=='local equation anchor; no inter-unit ordering edge' for x in refs),
      'distinct_nonself_reference_order_edges':sum(map(len,deps.values())),'logical_proof_dag_certified':False,
      'contextual_self_pointers':[x for x in refs if x['target']==x['unit']],
      'accepted_input_units':210,'staged_paper20_units':12,'proposed222_accepted':False,
      'displayed_reference_labels':sorted(VISIBLE_REFERENCES),'reference_display_wrapper_sha256':sha(REFERENCE_DISPLAY.encode()),
      'initial_trial_receipt_sha256':INITIAL_RECEIPT_SHA,'initial_artifacts_preserved':initial_count,
      'reference_display_scope':'Only the three proposed moduli reference blocks are made visible inside their own unit groups; all222 mathematical unit bytes and the pinned preamble remain unchanged.',
      'all_accepted_mathematical_bytes_preserved':True,'all_staged_mathematical_bytes_preserved':True,'explicit_reference_aliases':ALIASES,
      'own_wrapper_packages':['amssymb','mathrsfs'],'own_wrapper_environment':['reference: displayed locally in the three proposed moduli units'],'native_environment_gate':'PASS: all native record kinds belong to the explicit format list; no compatibility corollary environment supplied.',
      'unit_local_notation':{'sites-cohomology':{'source':P18+':28-48','macro_definitions_sha256':sha(P18_MACROS.encode()),'scope':'Local group around each accepted XVIII unit; no notation override in earlier homes.'}} if 'sites-cohomology' in homes else {},
      'accepted_paper19_notation':'All22 accepted XIX units retain their already expanded notation; no XVIII macros are injected into them.',
      'paper20_local_notation':{'source':p20_source,'macro_definitions_sha256':sha(p20_macros.encode()),'scope':'Local groups around the12 staged XX units only; no accepted notation is changed.'},
      'paper20_bibliography_scope':'Each proposed native home receives a separate -paper20 citation namespace; only wrapper keys are changed.',
      'bibliography_style':'amsplain','bibliography_style_reason':'Numeric AMS labels avoid the observed amsalpha truncation of the protected accented author name in divisors--Le1968; accepted bibliography fields remain byte-preserved except the documented key namespace.',
      'layout_adjustment':{'text_width_added_pt':32,'pinned_text_width_pt':360,'extension_text_width_pt':392,'each_side_margin_reduced_pt':16,'scope':'Own wrapper only, centred and printable; parent authorized this modest Stacks-like width adjustment.'},
      'pdf_destination_policy':'hypertexnames=false in the extension only; numeric hyperlink identities avoid duplicate destinations from explicitly tagged local equations, without changing visible equation numbers or labels.',
      'cited_home_key_pairs':len(citation_keys),
      'chapter_sha256':sha(chapter),'bibliography_sha256':sha(bib),'input_records_sha256':sha(records_bytes),
      'single_chapter_home_policy':'Single volume extension placed after the latest required source chapter; original per-unit home assignments remain unchanged. Parent must accept this assembly presentation as the chapter-placement choice.',
      'style_limits':['The accepted theorem-noetherian-adic-cohen-lifting retains a contextual self-reference, contrary to the strict upstream no-self-reference style; no circular proof is inferred.','The chapter uses numeric AMS bibliography labels rather than the pinned examples\u2019 alphabetic labels; this avoids an observed BibTeX label failure without rewriting accepted author fields.'],
      'status':'PROPOSED222 ASSEMBLED; not accepted; actual upstream Makefile build and scoped PDF inspection pending','current_worker':WHO,
      'central_mutations':False,'accepted_unit_mutations':False,'source_mutations':False,'new_proof_events':0,'new_tags':0}
    dump(dest/'assembly.json',report);dump(dest/'input_hashes.json',inputs);dump(dest/'upstream_hashes.json',source_files)
    dump(dest/'unit_order.json',unit_map);dump(dest/'reference_audit.json',refs);dump(dest/'bibliography_map.json',bibliography_map)
    dump(OUT/'LATEST.json',{'snapshot':snapshot,'status':report['status'],'assembly_sha256':digest(dest/'assembly.json')})
    return snapshot

def prepare_copy(snapshot):
    dest=OUT/snapshot;work=WORK/snapshot;upstream=work/'upstream';meta=json.loads((dest/'assembly.json').read_text())
    if not upstream.exists():shutil.copytree(S,upstream)
    hashes=json.loads((dest/'upstream_hashes.json').read_text())
    for item in hashes:assert digest(S/item['path'])==item['sha256'],item['path']
    # Reset only three integration files in the isolated copy before patching.
    for name in ['Makefile','preamble.tex','chapters.tex']:shutil.copyfile(S/name,upstream/name)
    raw=texread(upstream/'Makefile');stems,span=stems_and_span(raw);stems.insert(stems.index(meta['registration_after'])+1,CHAPTER)
    lines=[];line='LIJST ='
    for stem in stems:
        if len(line)+len(stem)+1>74:lines.append(line+' \\');line='\t'+stem
        else:line+=' '+stem
    lines.append(line);nl='\r\n' if '\r\n' in raw else '\n';replacement=nl.join(lines)
    (upstream/'Makefile').write_bytes((raw[:span[0]]+replacement+raw[span[1]:]).encode())
    raw=(upstream/'preamble.tex').read_bytes();addition=('\n% Original volume-extension registration.\n\\externaldocument['+CHAPTER+'-]{'+CHAPTER+'}\n').encode()
    (upstream/'preamble.tex').write_bytes(raw+addition)
    raw=texread(upstream/'chapters.tex');anchor=meta['registration_after'];pattern=r'(\\item \\hyperref\['+re.escape(anchor)+r'-section-phantom\]\{[^\n]+\}\r?\n)'
    addition='\\item \\hyperref['+CHAPTER+'-section-phantom]{AI Extension: Volume III.D}\n'
    raw,n=re.subn(pattern,lambda m:m.group(1)+addition,raw,count=1);assert n==1
    before=stems.index(CHAPTER)
    raw=re.sub(r'\\setcounter\{enumi\}\{(\d+)\}',lambda m:'\\setcounter{enumi}{'+str(int(m.group(1))+(int(m.group(1))>=before))+'}',raw)
    (upstream/'chapters.tex').write_bytes(raw.encode())
    for ext in ['.tex','.bib']:shutil.copyfile(dest/(CHAPTER+ext),upstream/(CHAPTER+ext))
    (upstream/'tmp').mkdir(exist_ok=True)
    assert digest(upstream/'my.bib')==digest(S/'my.bib')
    changes=[]
    for item in hashes:
        p=upstream/item['path'];current=digest(p)
        if current!=item['sha256']:changes.append(item['path'])
    assert set(changes)=={'Makefile','preamble.tex','chapters.tex'},changes
    dump(work/'registration.json',{'original_source_files_unchanged':True,'copy_only_changed_upstream_files':changes,'makefile_original_sha256':digest(S/'Makefile'),'makefile_registered_copy_sha256':digest(upstream/'Makefile'),'original_my_bib_unchanged':True,'registration_after':anchor,'new_chapter':CHAPTER})
    return upstream

def tex_environment(work):
    env=os.environ.copy();cache=work/'tex-cache';local=cache/'texmf';var=cache/'texmf-var';conf=cache/'texmf-config'
    for p in [local,var,conf]:p.mkdir(parents=True,exist_ok=True)
    env['TEXMF']='{'+','.join(map(str,[local,var,Path('/usr/share/texlive/texmf-dist'),Path('/usr/share/texmf')]))+'}'
    env['TEXMFVAR']=str(var);env['TEXMFCONFIG']=str(conf)
    fmt=var/'web2c/pdftex';fmt.mkdir(parents=True,exist_ok=True)
    if not (fmt/'pdflatex.fmt').exists():
        with (cache/'format-build.log').open('w') as f:
            subprocess.run(['pdftex','-ini','-etex','-interaction=nonstopmode','-halt-on-error','-jobname=pdflatex','-progname=pdflatex','pdflatex.ini'],cwd=fmt,env=env,stdout=f,stderr=subprocess.STDOUT,check=True)
    maps=[]
    for name in ['lm.map','cm.map','cmextra.map','symbols.map','rsfs.map','euler.map','xypic.map']:
        p=subprocess.run(['kpsewhich',name],env=env,text=True,capture_output=True)
        if p.returncode==0 and p.stdout.strip():maps.append(Path(p.stdout.strip()).read_text())
    target=local/'fonts/map/pdftex';target.mkdir(parents=True,exist_ok=True);(target/'pdftex.map').write_text('\n'.join(maps))
    return env

def build(snapshot,jobs,execute_reviewed):
    assert execute_reviewed, 'Actual Make execution requires explicit root review and the --execute-reviewed flag.'
    guard_initial_trial()
    config=json.loads((INPUTS/'proposal_inputs.json').read_text())
    for g in config['guards']:assert digest(D/g['path'])==g['sha256'],g['path']
    assert jobs==1, 'Pinned xr-hyper auxiliary imports require a serial build; parallel passes were observed to read incomplete .aux files.'
    work=WORK/snapshot;upstream=prepare_copy(snapshot);env=tex_environment(work)
    engine='pdflatex -interaction=nonstopmode -halt-on-error -file-line-error'
    command=['make','-j',str(jobs),'FOO_LATEX='+engine,'PDFLATEX='+engine,CHAPTER+'.pdf']
    started=now();stamp=started.replace(':','-');attempt=work/'attempts'/stamp;attempt.mkdir(parents=True,exist_ok=False)
    pdf=upstream/(CHAPTER+'.pdf')
    if pdf.exists():pdf.unlink()  # This own generated target must not be a stale success artifact.
    rawlog=attempt/'make-build.log'
    with rawlog.open('w') as f:p=subprocess.run(command,cwd=upstream,env=env,stdout=f,stderr=subprocess.STDOUT)
    shutil.copyfile(rawlog,work/'make-build.log')
    log=(upstream/(CHAPTER+'.log')).read_text(errors='replace') if (upstream/(CHAPTER+'.log')).exists() else ''
    unresolved=re.findall(r'(?:LaTeX Warning: (?:Reference|Citation)[^\n]+|There were undefined (?:references|citations))',log)
    overfull=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([0-9.]+)pt',log)]
    repeated=re.findall(r'LaTeX Warning: Label[^\n]+multiply defined',log)
    duplicate_destinations=len(re.findall(r'destination with the same identifier',log))
    destination_ids=[re.sub(r'\s+','',x) for x in re.findall(r'name\{([^}]+)\}\) has been already used',log,re.S)]
    pages=None
    if pdf.exists():
        info=subprocess.run(['pdfinfo',str(pdf)],text=True,capture_output=True).stdout
        m=re.search(r'^Pages:\s+(\d+)',info,re.M);pages=int(m.group(1)) if m else None
    rawtext=rawlog.read_text(errors='replace');stems,_=stems_and_span(texread(upstream/'Makefile'));expected=stems+['fdl','index']
    completed=[name for name in expected if (upstream/(name+'.foo')).exists()]
    executed=re.findall(r'^touch ([^\s]+)\.foo\s*$',rawtext,re.M)
    artifacts={}
    for name in [CHAPTER+'.log',CHAPTER+'.blg',CHAPTER+'.bbl','registration.json']:
        source=(work/name) if name=='registration.json' else upstream/name
        if source.exists():shutil.copyfile(source,attempt/name);artifacts[name]=digest(attempt/name)
    result={'snapshot':snapshot,'started_at_utc':started,'finished_at_utc':now(),'command':command,'working_directory':str(upstream.relative_to(BASE)),'make_exit_code':p.returncode,
      'build_kind':'Proposed222 citation-visible successor: actual registered-copy upstream Makefile chapter target on210 accepted plus12 staged XX units. Its complete auxiliary prerequisite set is counted below. Not acceptance of222, a complete book, a tagged edition, publication or proof check.',
      'helper_sha256':digest(Path(__file__).resolve()),'assembly_sha256':digest(OUT/snapshot/'assembly.json'),
      'expected_auxiliary_targets':len(expected),'completed_auxiliary_targets':len(completed),'auxiliary_targets_executed_this_attempt':len(executed),
      'missing_auxiliary_targets':sorted(set(expected)-set(completed)),'bibtex_target_complete':(upstream/(CHAPTER+'.bar')).exists(),
      'pdf_exists':pdf.exists(),'pdf_sha256':digest(pdf) if pdf.exists() else None,'pages':pages,
      'undefined_references_or_citations':unresolved,'overfull_pt':overfull,'overfull_above_2pt':sum(x>2 for x in overfull),
      'multiply_defined_label_warnings':repeated,
      'duplicate_pdf_destination_warning_count':duplicate_destinations,'duplicate_pdf_destination_identifiers':destination_ids,
      'full_trial_log':str(rawlog.relative_to(BASE)),'full_trial_log_sha256':digest(rawlog),'full_trial_log_retained':True,
      'scratch_diagnostic_artifact_hashes':artifacts,
      'visual_review':'Pending; this build report claims no page inspection. PDF remains in scratch.',
      'engine':subprocess.run(['pdflatex','--version'],text=True,capture_output=True).stdout.splitlines()[0],
      'central_mutations':False,'accepted_unit_mutations':False,'source_mutations':False,'new_proof_events':0,'new_tags':0}
    result['initial_artifacts_preserved']=guard_initial_trial()
    result['reference_display_scope']='Three proposed moduli reference fields displayed; native bytes unchanged.'
    result['input_guard_paths_verified']=len(config['guards'])
    result['input_guard_mismatches']=[g['path'] for g in config['guards'] if not (D/g['path']).is_file() or digest(D/g['path'])!=g['sha256']]
    result['all_input_guards_unchanged']=not result['input_guard_mismatches']
    dump(attempt/'build.json',result);dump(work/'build.json',result)
    assert result['all_input_guards_unchanged'], 'Input changed during actual build; preserve attempt and stop.'
    print(json.dumps({k:v for k,v in result.items() if k!='undefined_references_or_citations'},indent=2))
    print(json.dumps({'undefined_reference_or_citation_count':len(unresolved)}))
    return p.returncode

def collect(snapshot):
    dest=OUT/snapshot;work=WORK/snapshot
    for name in ['build.json','registration.json']:
        data=json.loads((work/name).read_text());dump(dest/name,data)
    result=json.loads((dest/'build.json').read_text())
    status='Upstream Makefile trial failed; no successful build claimed' if result['make_exit_code'] else 'Upstream Makefile chapter build succeeded; layout and visual-review gates remain separately scoped'
    dump(OUT/'LATEST.json',{'snapshot':snapshot,'status':status,'assembly_sha256':digest(dest/'assembly.json'),'build_sha256':digest(dest/'build.json')})
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['assemble','build','collect']);p.add_argument('--snapshot');p.add_argument('--jobs',type=int,default=1);p.add_argument('--execute-reviewed',action='store_true');a=p.parse_args();OUT.mkdir(parents=True,exist_ok=True);WORK.mkdir(parents=True,exist_ok=True)
    if a.mode=='assemble':print(json.dumps({'snapshot':assemble()}))
    else:
        snapshot=a.snapshot or json.loads((OUT/'LATEST.json').read_text())['snapshot']
        assert re.fullmatch(r'proposed-222-[0-9a-f]{12}-[0-9a-f]{8}',snapshot)
        if a.mode=='build':raise SystemExit(build(snapshot,a.jobs,a.execute_reviewed))
        result=collect(snapshot)
        print(json.dumps({k:v for k,v in result.items() if k!='undefined_references_or_citations'},indent=2))
        print(json.dumps({'undefined_reference_or_citation_count':len(result['undefined_references_or_citations'])}))

if __name__=='__main__':main()
