#!/usr/bin/env python3
"""Refresh the prepared, unfiled workbench from original deliverables only.

Run: python checks/code/VOL_III_D_SCHEMES_refresh_workbench.py --max-paper 13
After the final integration: omit --max-paper.  Expected: JSON status PASS,
one statement row for every printed labelled result, and verified manifests.
No registry number, permanent statement tag, commit, deposit or push is made.
Only the generated workbench is replaced; all originating files stay unchanged.
The standard library suffices.  A deposited version is never overwritten.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, os, re, shutil, tempfile
from pathlib import Path

VOLUME = 'VOL_III_D_SCHEMES'
LIMIT = 5_000_000
TEXT = {'.md', '.txt', '.tsv', '.json', '.py', '.tex', '.bib'}
ENV = re.compile(r'\\begin\{(maintheorem|theorem|lemma|proposition|corollary|example|remark|definition)\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}', re.S)
FILE_REF = re.compile(r'(?<![\w.-])(?:records|code|stacks_units)/[A-Za-z0-9_./-]+\.(?:md|txt|tsv|json|py|tex|bib)')
EMAIL = re.compile(r'(?<![\w./])[-\w.+]+@[-\w.]+\.[A-Za-z]{2,}(?![\w/])')
# Recognize rooted host paths, not a /home/ component inside a public URL
# such as McMullen's author-hosted Harvard course notes.
HOST = re.compile(r'(?<![\w.:/~\-])(?:/workspace/|[external-host-path])[^\s\"\'<>`;,\)\]}]+')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_tsv(path):
    if not path.exists(): return []
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def write_tsv(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n', extrasaction='ignore')
        w.writeheader(); w.writerows(rows)


def json_out(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True)+'\n', encoding='utf-8')


def group(text, pos):
    """Read a balanced BibTeX/LaTeX brace group."""
    if pos >= len(text) or text[pos] != '{': return '', pos
    start, depth = pos+1, 1; pos += 1
    while pos < len(text):
        if text[pos] == '\\': pos += 2; continue
        if text[pos] == '{': depth += 1
        if text[pos] == '}':
            depth -= 1
            if not depth: return text[start:pos], pos+1
        pos += 1
    raise ValueError('Unclosed brace group')


def bib_entries(text):
    result = []
    for m in re.finditer(r'@([A-Za-z]+)\s*\{', text):
        if m.group(1).lower() in {'comment', 'preamble', 'string'}: continue
        body, _ = group(text, m.end()-1)
        if ',' not in body: continue
        key, fields = body.split(',', 1); row = {'citation_key': key.strip(), 'entry_type': m.group(1)}
        pos = 0
        while pos < len(fields):
            f = re.search(r'([A-Za-z][A-Za-z0-9_]*)\s*=\s*', fields[pos:])
            if not f: break
            name = f.group(1).lower(); pos += f.end()
            if fields[pos:pos+1] == '{': value, pos = group(fields, pos)
            elif fields[pos:pos+1] == '"':
                end = pos+1
                while end < len(fields) and (fields[end] != '"' or fields[end-1] == '\\'): end += 1
                value = fields[pos+1:end]; pos = end+1
            else:
                end = fields.find(',', pos); end = len(fields) if end < 0 else end
                value = fields[pos:end].strip(); pos = end+1
            row[name] = ' '.join(value.split())
        result.append(row)
    return result


def aux_labels(path):
    labels = {}
    if not path.exists(): return labels
    for line in path.read_text(encoding='utf-8', errors='replace').splitlines():
        if not line.startswith('\\newlabel{'): continue
        name, pos = group(line, len('\\newlabel'))
        if pos >= len(line) or line[pos] != '{': continue
        values, _ = group(line, pos); number, pos = group(values, 0); page, _ = group(values, pos)
        labels[name] = (number, page)
    return labels


def clean_tex(text):
    text = re.sub(r'\\label\{[^}]*\}', '', text)
    return re.sub(r'\s+', ' ', text).strip()


def portable(text, root, destination_map):
    original = text
    # Strip known host prefixes before resolving internal links.  Source/cache
    # locations remain relative citation locators; their contents are not copied.
    text = text.replace(str(root.parent)+os.sep, '')
    text = text.replace('', '')
    text = HOST.sub('[external-host-path]', text)
    text = re.sub(r'\b[A-Za-z]:\\(?:[^\s\"\'<>`]+)', '[external-host-path]', text)
    text = EMAIL.sub('[email omitted]', text)
    for old in sorted(destination_map, key=len, reverse=True):
        text = re.sub(r'(?<![A-Za-z0-9_./-])'+re.escape(old)+r'(?![A-Za-z0-9_./-])', destination_map[old], text)
    return text, text != original


def eligible_file(path, root):
    if not path.is_file() or path.is_symlink(): return False
    try: rel = path.relative_to(root)
    except ValueError: return False
    if rel.parts[0] not in {'records', 'code', 'stacks_units'}: return False
    if path.suffix.lower() not in TEXT: return False
    if any(x in rel.parts for x in ('__pycache__', 'workbench', 'source', 'research_cache')): return False
    return not re.search(r'(?:conversation|chat_transcript|raw_messages|prompt_attachment|source_extract)', path.name, re.I)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--deliverables', type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument('--max-paper', type=int, default=999)
    ns = ap.parse_args(); root = ns.deliverables.resolve(); target = root/'workbench'
    if target.exists() and (not (target/'PREPARED_WORKBENCH.json').is_file() or any(target.rglob('DEPOSITED.md'))):
        raise SystemExit('Refusing to overwrite an unrecognized or deposited workbench.')
    cross = read_tsv(root/'CROSSWALK.tsv'); checks = read_tsv(root/'CHECK_EVENTS.tsv')
    entries = {r['eid']: r for r in read_tsv(root/'INDEX_STAGING/ENTRIES.tsv')}
    # Freeze the central table bytes used by this refresh; the script does not edit them.
    central = {n: sha((root/n).read_bytes()) for n in ('CROSSWALK.tsv','CHECK_EVENTS.tsv','INDEX_STAGING/ENTRIES.tsv')}
    records = [f for f in (root/'records').rglob('*') if eligible_file(f, root)]
    stage = Path(tempfile.mkdtemp(prefix='.workbench-prepare-', dir=root)); summaries=[]; skipped=[]; master=[]
    try:
        for paper_dir in sorted((root/'papers').iterdir()):
            m = re.match(r'(\d+)_', paper_dir.name)
            if not m or int(m[1]) > ns.max_paper: continue
            n = int(m[1]); num = f'{n:02d}'
            texs = list(paper_dir.glob(VOLUME+'_'+num+'_*.tex'))
            if len(texs) != 1: skipped.append({'paper':num,'reason':'single standalone TeX not present'}); continue
            tex=texs[0]; pdf=tex.with_suffix('.pdf'); bib=paper_dir/(VOLUME+'_'+num+'_references.bib')
            # Both the series reference name and a standalone same-stem bibliography are valid.
            if not bib.is_file(): bib=tex.with_suffix('.bib')
            deposit=paper_dir/(VOLUME+'_'+num+'_deposit.md'); build=paper_dir/'BUILD.md'
            gate=root/'records'/(VOLUME+'_'+num+'_publication_gate.json')
            if not all(f.is_file() for f in (pdf,bib,deposit,build)):
                skipped.append({'paper':num,'reason':'BUILD, prepared deposit, source, PDF or bibliography not complete'}); continue
            gate_data=json.loads(gate.read_text()) if gate.exists() else {}
            if n > 13 and gate_data.get('publication_gate') != 'PASS':
                skipped.append({'paper':num,'reason':'publication gate not recorded PASS'}); continue
            if gate_data.get('publication_gate') not in (None,'PASS'):
                skipped.append({'paper':num,'reason':'publication gate is not PASS'}); continue
            for key,f in [('tex_sha256',tex),('pdf_sha256',pdf),('bibliography_sha256',bib)]:
                if gate_data.get(key) and gate_data[key] != sha(f.read_bytes()):
                    raise ValueError(f'Paper {num}: gate hash differs for {f.name}')
            reltex=tex.relative_to(root).as_posix(); paper_cross={r['paper_label']:r for r in cross if r['paper']==reltex}
            source=tex.read_text(); statement_matches=list(ENV.finditer(source)); labels=aux_labels(tex.with_suffix('.aux'))
            printed=[]; missing=[]
            for match in statement_matches:
                lm=re.search(r'\\label\{([^}]+)\}',match[3])
                if not lm: raise ValueError(f'Paper {num}: printed statement has no label')
                label=lm[1]
                if label not in paper_cross: missing.append(label)
                printed.append((match,label))
            if missing:
                skipped.append({'paper':num,'reason':'central integration incomplete','missing_labels':missing}); continue
            if set(paper_cross) != {label for _,label in printed}:
                raise ValueError(f'Paper {num}: crosswalk and printed statement labels disagree')
            version=stage/'prepared'/('paper-'+num)/'v1'; version.mkdir(parents=True)
            canonical={r['eid'] for r in paper_cross.values()}
            aliases={x.strip() for r in paper_cross.values() for x in r.get('consolidated_ids','').split(';') if x.strip()}
            selected_checks=[r for r in checks if r['statement_id'] in canonical|aliases]
            selected=set([tex,pdf,bib,deposit,build]+list(paper_dir.glob('*_build.json')))
            if gate.exists(): selected.add(gate)
            # Actual record references plus paper-scoped audit filenames.  No source cache.
            refs='\n'.join(r.get('record_at','') for r in selected_checks)
            for name in FILE_REF.findall(refs):
                f=root/name
                if eligible_file(f,root): selected.add(f)
            rx=re.compile(r'(?:'+re.escape(VOLUME)+'_'+num+r'(?:_|\b)|PAPER'+num+r'(?:_|\b)|paper'+num+r'(?:_|\b))',re.I)
            for f in records:
                if rx.search(f.name): selected.add(f)
            for r in paper_cross.values():
                f=root/r.get('unit_file','')
                if eligible_file(f,root): selected.add(f)
            build_code=root/'code'/(VOLUME+'_build.py')
            if eligible_file(build_code,root): selected.add(build_code)
            # Follow only explicit links to original deliverable records/programs.
            queue=list(selected); seen=set()
            while queue:
                f=queue.pop()
                if f in seen or f.suffix not in TEXT: continue
                seen.add(f)
                txt=f.read_text(encoding='utf-8',errors='replace').replace(str(root)+os.sep,'')
                for name in FILE_REF.findall(txt):
                    q=root/name
                    if q not in selected and eligible_file(q,root): selected.add(q); queue.append(q)
            mapping={}
            for f in selected:
                rel=f.relative_to(root).as_posix()
                mapping[rel]=('paper/'+f.name) if f.parent==paper_dir else ('checks/'+rel)
            own=[]; excluded=[]
            for f in sorted(selected):
                rel=f.relative_to(root).as_posix(); data=f.read_bytes(); origsha=sha(data)
                if len(data)>LIMIT:
                    excluded.append({'original_file':rel,'sha256':origsha,'bytes':len(data),'reason':'format1 size limit; preserve generating program/hash'}); continue
                dest=mapping[rel]; transformed=False
                if f.suffix in TEXT:
                    txt,transformed=portable(data.decode('utf-8'),root,mapping); data=txt.encode('utf-8')
                q=version/dest; q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data)
                own.append({'original_file':rel,'original_sha256':origsha,'packaged_file':dest,'packaged_sha256':sha(data),'bytes':len(data),'portable_copy':str(transformed).lower(),'ownership':'original deliverable; external literature not copied'})
            check_rows=[]
            for r in selected_checks:
                c={k:portable(str(v),root,mapping)[0] for k,v in r.items()};check_rows.append(c)
            write_tsv(version/'CHECK_EVENTS.tsv',['event_id','statement_id','date','who','type','scope','outcome','record_at'],check_rows)
            statement_rows=[]
            for match,label in printed:
                cw=paper_cross[label]; eid=cw['eid']; entry=entries.get(eid,{})
                if not entry: raise ValueError(f'{eid}: INDEX entry absent')
                number,page=labels.get(label,('',''))
                proof=portable(entry.get('proof_at',''),root,mapping)[0]
                own_checks=[r['event_id'] for r in selected_checks if r['statement_id']==eid]
                row={'draft_id':eid,'permanent_tag':'','kind':'theorem' if match[1]=='maintheorem' else match[1],
                     'printed_number':number,'title':clean_tex(match[2] or label.replace('-',' ')),
                     'statement':clean_tex(match[3]),'paper_tex':'paper/'+tex.name,'paper_pdf':'paper/'+pdf.name,
                     'pdf_page':page,'paper_label':label,'statement_at':f'paper/{tex.name}:{source[:match.start()].count(chr(10))+1}-{source[:match.end()].count(chr(10))+1}',
                     'proof_at':proof,'check_event_ids':' ; '.join(own_checks),'check_table':'CHECK_EVENTS.tsv',
                     'check_records':' ; '.join(sorted({portable(r.get('record_at',''),root,mapping)[0] for r in selected_checks if r['statement_id']==eid})),
                     'credit':entry.get('provenance',''),'status':'prepared-unfiled; existing check scopes retained'}
                if not row['proof_at'] or not own_checks: raise ValueError(f'{eid}: proof/check locator missing')
                statement_rows.append(row);master.append(dict(row,paper=num,version=f'prepared/paper-{num}/v1'))
            fields=list(statement_rows[0]) if statement_rows else []
            write_tsv(version/'STATEMENTS.tsv',fields,statement_rows)
            source_rows=[]
            for b in bib_entries(bib.read_text()):
                source_rows.append({'citation_key':b['citation_key'],'author':b.get('author',''),'title':b.get('title',''),
                    'year':b.get('year',''),'publication':b.get('journal',b.get('booktitle',b.get('howpublished',''))),
                    'doi':b.get('doi',''),'url':b.get('url',''),'arxiv':b.get('eprint',''),
                    'source_sha256':b.get('sha256',''),'used_scope':b.get('note',''),'source_copy_included':'no'})
            write_tsv(version/'SOURCES.tsv',['citation_key','author','title','year','publication','doi','url','arxiv','source_sha256','used_scope','source_copy_included'],source_rows)
            write_tsv(version/'OWN_FILES.tsv',['original_file','original_sha256','packaged_file','packaged_sha256','bytes','portable_copy','ownership'],own)
            write_tsv(version/'EXCLUDED.tsv',['original_file','sha256','bytes','reason'],excluded)
            md=['# Paper '+num+' — prepared version','',
                '**Prepared and unfiled.** No permanent work number, statement tag, commit, filing page or public deposit is assigned. This mutable preparation is not a deposited version.','',
                f'Read [the paper](paper/{pdf.name}) and its [build instructions](paper/BUILD.md). The full statements, locators and existing identifiers are in [STATEMENTS.tsv](STATEMENTS.tsv); the checks retain their actual types and limitations in [CHECK_EVENTS.tsv](CHECK_EVENTS.tsv).','',
                '| Printed statement | Topic | Paper | Proof locator | Check records |','|---|---|---|---|---|']
            for row in statement_rows:
                title=row['title'].replace('|','\\|'); loc=row['proof_at'].replace('|','\\|')
                md.append(f"| {row['kind'].title()} {row['printed_number']} | {title} | [p. {row['pdf_page']}](paper/{pdf.name}#page={row['pdf_page']}) | `{loc}` | [events](CHECK_EVENTS.tsv), `{row['draft_id']}` |")
            md.extend(['','## Provenance and portability','',
                'Only original deliverables are included. External papers, scans, extracted text, attachments and research caches are excluded; SOURCES.tsv contains citations and the recorded use. Empty source-hash cells mean no hash was supplied by that bibliography, not an invented verification.','',
                'OWN_FILES.tsv records both originating and packaged hashes. Text copies remove host-specific paths and email addresses and redirect available deliverable links. Existing sealed-record hashes still identify the originating bytes; a portability copy is not represented as the immutable original. Historical computational receipts are not claims that the copied programs were rerun during packaging.','',
                'Programs retain their original instructions and expected results. Follow the paper BUILD.md and inspect program docstrings; preservation scripts that require exact original proof hashes must use the originating deliverables when a portable_copy flag is true. System-wide TeX paths in the build helper are platform defaults, not private host paths.','',
                'MANIFEST.sha256 covers every file in this prepared version except itself. No manifest hash is inserted into the paper, so the identity is non-self-referential. Filing must assign permanent identifiers and use the repository\'s actual check_workbench.py before any push. This preparation performs neither action.',''])
            (version/'README.md').write_text('\n'.join(md),encoding='utf-8')
            meta={'status':'prepared-unfiled','paper':num,'permanent_work_id':None,'permanent_statement_tags_assigned':False,
                  'commit':None,'deposited':False,'public_push':False,'format':'1 (22 November 2026), D007 prepared adaptation',
                  'statement_count':len(statement_rows),'check_event_count':len(check_rows),
                  'publication_gate':gate_data.get('publication_gate','PASS: first13 authorized; existing BUILD/deposit'),
                  'originating_tex_sha256':sha(tex.read_bytes()),'originating_pdf_sha256':sha(pdf.read_bytes()),
                  'originating_bibliography_sha256':sha(bib.read_bytes()),'central_input_hashes':central}
            json_out(version/'PREPARED.json',meta)
            files=sorted(q for q in version.rglob('*') if q.is_file())
            (version/'MANIFEST.sha256').write_text(''.join(sha(q.read_bytes())+'  '+q.relative_to(version).as_posix()+'\n' for q in files))
            # Validate the exact bytes just written, without editing anything.
            for line in (version/'MANIFEST.sha256').read_text().splitlines():
                digest,name=line.split('  ',1)
                if name=='MANIFEST.sha256' or sha((version/name).read_bytes())!=digest: raise ValueError('manifest validation failed')
            for q in files:
                if q.stat().st_size>LIMIT: raise ValueError('oversize packaged file')
                if q.suffix in TEXT:
                    txt=q.read_text()
                    if HOST.search(txt) or EMAIL.search(txt): raise ValueError('private host path/email survived in '+str(q.relative_to(version)))
            summaries.append({'paper':num,'version':f'prepared/paper-{num}/v1','statements':len(statement_rows),'checks':len(check_rows),
                'files':len(files),'manifest_sha256':sha((version/'MANIFEST.sha256').read_bytes())})
        if not summaries: raise ValueError('No fully integrated completed paper available')
        for name,digest in central.items():
            if sha((root/name).read_bytes())!=digest: raise ValueError('Central inputs changed during refresh; rerun at integration boundary')
        write_tsv(stage/'STATEMENTS.tsv',['paper','version']+[k for k in master[0] if k not in {'paper','version'}],master)
        index=['# Prepared schemes workbench','',
            '**Prepared, unfiled, and unpublished.** This is an original-deliverable package governed by workbench format1 and decisionD007. It assigns no permanent work or statement number, commit, registry page or public deposit.','',
            'Each result appears in the newcomer table below. Open its paper for the complete proof; follow the version README and STATEMENTS.tsv for exact proof/check locators. Existing EIDs are retained solely as draft identifiers.','',
            '| Paper | Every printed statement | Version and evidence | Manifest SHA-256 |','|---|---|---|---|']
        for r in summaries:index.append(f"| {r['paper']} | {r['statements']} | [{r['version']}]({r['version']}/README.md) | `{r['manifest_sha256']}` |")
        index.extend(['','## Newcomer statement table','','| Paper / printed result | Topic | Paper location | Proof and checks |','|---|---|---|---|'])
        for r in master:
            v=r['version'];title=r['title'].replace('|','\\|')
            index.append(f"| {r['paper']} / {r['kind']} {r['printed_number']} | {title} | [PDF p.{r['pdf_page']}]({v}/{r['paper_pdf']}#page={r['pdf_page']}) | [exact locators]({v}/STATEMENTS.tsv), [events]({v}/CHECK_EVENTS.tsv) |")
        index.extend(['','## Refresh and filing','','Run `python checks/code/VOL_III_D_SCHEMES_refresh_workbench.py` from the workbench parent, or run the script by its actual path. The script resolves the deliverable root from its own location; `--deliverables PATH` and `--max-paper N` are optional. It refuses deposited or unrecognized output trees, skips incomplete paper/integration gates, verifies manifests, and does not modify central metadata.','',
            'The originating deliverables retain their sealed files. Portable audit copies and original/package hashes are identified in each OWN_FILES.tsv. External source files and private conversations are not included. The format authority and source cache are not copied.','',
            'A later authorized filing must assign the permanent page, number, tags and commit, freeze a deposited version, and run the actual repository validator before a push. None is claimed here.',''])
        (stage/'README.md').write_text('\n'.join(index),encoding='utf-8')
        json_out(stage/'PREPARED_WORKBENCH.json',{'status':'prepared-unfiled','format':1,'generator':'code/'+Path(__file__).name,
            'versions':summaries,'skipped':skipped,'no_assigned_WB_or_commit':True,'no_deposit_or_push':True,'central_input_hashes':central})
        if target.exists(): shutil.rmtree(target)
        stage.rename(target)
        print(json.dumps({'status':'PASS','papers':len(summaries),'statements':len(master),'versions':summaries,'skipped':skipped},indent=2))
    except BaseException:
        shutil.rmtree(stage,ignore_errors=True)
        raise

if __name__=='__main__': main()
