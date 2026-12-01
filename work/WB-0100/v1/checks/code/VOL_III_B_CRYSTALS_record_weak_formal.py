"""File paper09 only after hash-locked proof, source, reader and page approval."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil

W = Path(__file__).resolve().parents[1]
paper = '09_weak_formal'
P = W / 'papers' / paper
stem = 'VOL_III_B_CRYSTALS_09_weak_formal'
prefix = 'C09-FINAL-'
model = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026; VOL_III_B_CRYSTALS/root'

def require(condition, message):
    if not condition:
        raise ValueError(message)

def inherited_ids(ids):
    return [eid for eid in ids if eid.startswith('E:')]

def local_ids(ids):
    return [eid for eid in ids if eid.startswith('N:')]

def record_credit(label):
    local = local_ids(M[label]['ids'])
    return join(M[label]['credit'],
                'Local registry IDs (not inherited ledger IDs): '+ ' ; '.join(local)
                if local else '')

def replace_reference_block(text, payload):
    begin = '% BEGIN PAPER09 VERIFIED REFERENCES'
    end = '% END PAPER09 VERIFIED REFERENCES'
    require(text.count(begin) == text.count(end), 'Unpaired paper09 bibliography markers')
    require(text.count(begin) <= 1, 'Duplicate paper09 bibliography blocks')
    replacement = begin+'\n'+payload.rstrip()+'\n'+end
    if begin not in text:
        return text+('' if text.endswith('\n') else '\n')+'\n'+replacement+'\n'
    first = text.index(begin)
    last = text.index(end, first)+len(end)
    return text[:first]+replacement+text[last:]

def read(p):
    with p.open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)

def write(p, fields, rows):
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('w', newline='') as f:
        r = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        r.writeheader(); r.writerows(rows)

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def join(*parts):
    return ' ; '.join(dict.fromkeys(x.strip() for x in ' ; '.join(parts).split(' ; ') if x.strip() and x.strip() != 'not yet performed'))

def block(name, marker, body):
    p = W / name
    s = p.read_text() if p.exists() else ''
    if marker not in s:
        p.write_text(s + '\n' + body.strip() + '\n')

a = json.loads((W/'audits/root/VOL_III_B_CRYSTALS_weak_formal_final_approval.json').read_text())
require(a['all_proof_gates'] == 'pass', 'Final proof approval is not pass')
require(all(a[k] is True for k in ['all_pages_inspected', 'expert_reading', 'newcomer_reading']), 'Reader/page approval must contain true booleans')
require(a['tex_sha256'] == sha(P/(stem+'.tex')), 'Approved TeX hash differs')
require(a['pdf_sha256'] == sha(P/(stem+'.pdf')), 'Approved PDF hash differs')
require(a['independent_C1_A3_outcome'] == 'pass', 'Independent C1/A3 approval is not pass')
# The prior proper-SNC approval does not approve the strengthened first filing.
require(a.get('boundary_scope') == 'finite_union_of_smooth_effective_Cartier_divisors',
        'Exact strengthened boundary scope must be approved')
require(a.get('boundary_scope_adopted') is True, 'Root has not approved the strengthened scope')
for base in ['independent_boundary_scope', 'boundary_scope_comparison', 'boundary_scope_insertion']:
    require(a.get(base+'_outcome') == 'pass', 'Unclosed boundary gate: '+base)
    record = Path(a[base+'_record'])
    record = record if record.is_absolute() else W/record
    require(record.is_file() and sha(record) == a[base+'_sha256'], 'Boundary record/hash mismatch: '+base)
boundary_proof = a['independent_boundary_scope_record']
boundary_comparison = a['boundary_scope_comparison_record']
boundary_insertion = a['boundary_scope_insertion_record']
boundary_integration = a['boundary_scope_integration_record']
integration_path = Path(boundary_integration)
integration_path = integration_path if integration_path.is_absolute() else W/integration_path
require(integration_path.is_file() and sha(integration_path) == a['boundary_scope_integration_sha256'],
        'Boundary integration receipt/hash mismatch')

t = (P/(stem+'.tex')).read_text()
aux = (P/(stem+'.aux')).read_text()
nums = {m[0]: m[1:] for m in re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}', aux)}
envs = []
for m in re.finditer(r'\\begin\{(maintheorem|theorem|lemma|proposition|corollary|definition|remark)\}(.*?)\\end\{\1\}', t, re.S):
    lab = re.search(r'\\label\{([^}]+)\}', m[2])[1]
    envs.append((lab, m[1], m[0]))
require(len(envs) == a['formal_environment_count'], 'Environment count differs from final approval')
require(len(envs) == 52, 'This reviewed boundary delta expects 52 formal environments')
require(sum(k == 'maintheorem' for _, k, _ in envs) == 7, 'Expected seven main theorems')
labels = [l for l, _, _ in envs]
require(len(labels) == len(set(labels)), 'Duplicate printed environment labels')
prep = json.loads((W/'audits/root/VOL_III_B_CRYSTALS_weak_formal_editorial_preparation.json').read_text())
_, dispositions = read(W/'audits/formal/VOL_III_B_CRYSTALS_weak_formal_dispositions.tsv')
_, extras = read(W/'audits/crystalline/VOL_III_B_CRYSTALS_weak_formal_support_extra_id_map.tsv')
require(len(dispositions) == len({r['item_id'] for r in dispositions}) == 44,
        'Expected 44 distinct current source IDs')
require(len(extras) == len({r['item_id'] for r in extras}) == 30,
        'Expected 30 distinct support-map items')
require(sum(r['fully_represented_in_current_paper9_source'] == 'yes' for r in extras) == 5,
        'Expected exactly five fully represented antecedents')
extras_by_id = {r['item_id']: r for r in extras}
M = {l: {'ids': [], 'credit': '', 'scope': ''} for l in labels}
for r in dispositions:
    old = r['item_id'].split('E:POLISH_CRISTAUX:', 1)[1].split('@', 1)[0]
    lab = prep['label_map'][old]
    require(lab in M, 'Missing final label for '+r['item_id'])
    M[lab]['ids'].append(r['item_id'])
    M[lab]['scope'] = r['checked_scope']
    M[lab]['credit'] = r['credited_to']+' '+r['primary_inputs']+' '+r['repair_or_qualification']
for r in extras:
    if r['fully_represented_in_current_paper9_source'] == 'yes':
        target = next(l for l in M if r['current_source_target'] in M[l]['ids'])
        M[target]['ids'].append(r['item_id'])
for l in M:
    if not M[l]['ids']:
        M[l]['ids'] = ['N:VOL_III_B_CRYSTALS:'+l]
        M[l]['scope'] = 'Exact printed supporting statement; not an additional main theorem.'
        M[l]['credit'] = {
            'def-wf-site': 'Grothendieck cote 7, archive sheets 17–18, scans 18–19; precise flat no-PD nilpotent-test definition, not a new result.',
            'rem-wf-torsion': 'Supporting coefficient-sequence explanation of the affine-line torsion-free conclusion.',
            'rem-wf-perfect-etale-boundary': 'Arithmetic SpecFp example separates ordinary infinitesimal and constant-etale cohomology; Stacks Tag 04JI.',
            'lem-wf-dense-open-full-faithfulness': 'Supporting prescribed-arrow extension on a dense open, separately proved in C1/A3 section 8 and the checked root local-gluing fragment. Full faithfulness is not arbitrary-boundary essential surjectivity. The fresh boundary worker independently proves only the one-divisor arrow scope needed for its assembly.',
            'lem-wf-artin-detection': 'Supporting finite-Artin detector from the separately frozen A1/B1 reconstruction; exact final insertion checked. Berthelot Rigide I, section 0.1.2, p. 8, is a classical residue-field input.',
            'lem-wf-extension-lattice': 'Explicit finite-rank lattice intersection from the independent proper-effectivity reconstruction; ordinary completion facts are classical.',
            'lem-wf-snc-pole-regularity': 'Supporting all-Hasse-order regularity; finite nilpotents and the original coefficient ring are retained.',
            'lem-wf-integral-pullback': 'Supporting all-test integral pullback and finite constant-extension compatibility; local weak maps, evaluated Taylor values and integral intersection.'
        }.get(l, 'New supporting assertion, with complete printed proof and exact approval record; no inherited identity invented.')

# Preserve frozen source scopes; four final statements explicitly strengthen them.
scope_overrides = {
    'thm-wf-snc-boundary-restriction': 'For every smooth separated finite-type X over any perfect field k of characteristic p>0, restriction of integral structural H1 is a canonical W(k)-linear isomorphism after removing a finite union of globally smooth effective Cartier divisors. Equivalently, the printed reduced Cartier boundary has finitely many irreducible components which are smooth Cartier divisors. No properness, connectedness, geometric connectedness, transversality, dimension bound or global lift is assumed. Empty boundary and positive multiplicities on the same support are allowed.',
    'cor-wf-snc-integral-image': 'The first integral-image equality holds under the broadened finite smooth-component boundary hypotheses, by canonical rational comparison and integral restriction. Only the additional constant-etale formula assumes that k is algebraically closed and X admits a smooth proper W(k)-lift, hence X is proper. No surjectivity onto all rigid H1 is asserted.',
    'cor-wf-smooth-divisor-restriction': 'Integral H1 restriction is a canonical W(k)-linear isomorphism for every smooth separated finite-type X over perfect k and any smooth effective Cartier divisor, possibly empty or disconnected. No properness, connectedness, transversality, dimension bound or global lift is assumed.',
    'cor-wf-smooth-divisor-integral-image': 'The first integral-image equality holds for a smooth divisor in every smooth separated finite-type ambient X over perfect k. Only the additional constant-etale formula requires algebraically closed k and a smooth proper W(k)-lift of X, so X is proper. No unrestricted rigid surjectivity or perfect-field etale extension is asserted.',
}
require(set(scope_overrides) <= set(M), 'Missing strengthened printed statement')
require('lem-wf-dense-open-full-faithfulness' in M, 'Missing reviewed dense-open supporting lemma')
for label, final_scope in scope_overrides.items():
    M[label]['inherited_scope'] = M[label]['scope']
    M[label]['scope'] = final_scope
    M[label]['credit'] = join(M[label]['credit'],
        'Explicit strict strengthening at the stable label; original E hypotheses and historical check remain unchanged.',
        'Frozen inherited scope: '+M[label]['inherited_scope'])
M['lem-wf-dense-open-full-faithfulness']['scope'] = 'For a smooth separated finite-type k-scheme S over perfect k and a dense open T meeting every connected component, every prescribed isomorphism between the restrictions of two additive structural-sheaf torsors extends uniquely over S. This is full faithfulness, not extension of arbitrary objects across an arbitrary boundary.'

proofs = {
    'thm-wf-affine': 'Section4; direct integral coefficient and all-test detector proof',
    'prop-wf-rational': 'Section5; residue/logarithm calculation and full-test rational detector',
    'thm-wf-nolift': 'Sections6–7, including both rational detectors and degree-one globalization',
    'thm-wf-integral-rational-injection': 'Section8; finite-diagonal constants, torsion-free coefficient sequence and finite-cover denominator bound',
    'thm-wf-general-integral-finiteness': 'Section 9 and the complete subsection An alteration proof of integral finiteness in Section 15',
    'cor-wf-coefficient-limit-cokernel': 'Section9; finite-coefficient exact sequences and explicit inverse-limit argument',
    'thm-wf-affine-second-torsion': 'Section10; every finite coefficient level and the K/W direct-sum injection',
    'prop-wf-smooth-rational': 'Section6; closed forms, evaluated Taylor transport, full detection and Cech gluing',
    'prop-wf-proper-finiteness': 'Section11; ordinary-to-crystalline map, normalization and injection',
    'thm-wf-proper-integral-comparison': 'Section11; crystalline comparison/approximation and distinct convergent-isocrystal lattice proof',
    'cor-wf-proper': 'Section11, constant-etale interpretation with both stated extra assumptions',
    'cor-wf-elliptic': 'Section12; Cartier/Artin–Schreier and two de Rham calculations',
    'thm-wf-snc-boundary-restriction': 'Section 15: local lifted-pair extension, unique-arrow gluing and finite iteration prove the full smooth-component theorem; the ordinary proof retains proper strict-SNC scope and the global-rational proof retains strict-SNC scope',
    'cor-wf-snc-integral-image': 'Section 15, canonical rational comparison and integral restriction give the broadened first image equality; proper comparison is used only for the additional etale formula',
    'cor-wf-smooth-divisor-restriction': 'Section15, smooth-boundary special case',
    'cor-wf-smooth-divisor-integral-image': 'Section 15, broadened smooth-boundary image equality; the additional etale formula retains algebraically closed k and a smooth proper lift',
    'cor-wf-curve-compactification': 'Section 15, subsection Open curves and their integral image; proper ambient curve and arbitrary finite separable residue fields',
    'cor-wf-curve-integral-image': 'Section 15, subsection Open curves and their integral image; proper ambient curve, integral image and explicit P1 consequences',
    'lem-wf-dense-open-full-faithfulness': 'Section 15, subsection Local extension and unique gluing; separately justified arbitrary-dense-open prescribed-arrow result, not arbitrary-boundary object extension',
}
rootproof = 'audits/root/VOL_III_B_CRYSTALS_weak_formal_statement_only_reconstruction.md'
rootpost = 'audits/root/VOL_III_B_CRYSTALS_weak_formal_postfreeze_comparison.md'
A1 = 'audits/descent/VOL_III_B_CRYSTALS_weak_formal_A1_B1_independent_reconstruction.md'
B23 = 'audits/descent/VOL_III_B_CRYSTALS_weak_formal_B2_B3_independent_reconstruction.md'
C1A3 = a['independent_C1_A3_record']
ind = {
    'thm-wf-affine': (rootproof+' ; '+A1, 'Root D1 coefficient calculation, with separately reconstructed A1 input; the failed earlier root A1 detector is not credited.'),
    'thm-wf-nolift': (A1, 'Complete new proof-unexposed finite-Artin reconstruction, replacing the failed root enlargement route as independent evidence.'),
    'thm-wf-integral-rational-injection': (rootproof+' ; '+A1, 'Root A2 finite-jet constants and coefficient argument; valid finite tests. Rational identification supplied by the separate A1 proof.'),
    'thm-wf-general-integral-finiteness': (C1A3, 'Separate proof-unexposed A3 reconstruction; earlier root altered proof and exposed repairs remain separately qualified.'),
    'thm-wf-affine-second-torsion': (rootproof, 'Root D2 all-level power sums, disjoint prime-to-p supports and Bockstein K/W injection, with classical coefficient exactness.'),
    'thm-wf-proper-integral-comparison': (B23+' ; '+A1, 'Separate B2/B3 reconstruction; previously explicit A1/B1 normalization and full-test finite-jet compatibility supplied by the separately frozen A1/B1 proof.'),
    'thm-wf-snc-boundary-restriction': (C1A3+' ; '+boundary_proof+' ; '+boundary_comparison, 'Earlier C1 reconstruction retained at its exact scope; a separate same-model proof-unexposed reconstruction proves the finite smooth-component boundary theorem with five stated black boxes. Its whole comparison is source-exposed. Root’s earlier repairs and later integration remain distinct.')
}
inf, inv = read(W/'VOL_III_B_CRYSTALS_inventory.tsv'); ix = {r['item_id']:r for r in inv}
require(len(ix) == len(inv), 'Duplicate inventory IDs')
require({x['item_id'] for x in extras if x['item_id'] not in ix} == {'E:stacks:tag-0EVY'},
        'Unexpected missing support inventory item; only the recorded outside-inventory Stacks input may be skipped')
ef, events = read(W/'CHECK_EVENTS.tsv')
events = [r for r in events if not r['event_id'].startswith(prefix)]
checks = {l:[] for l in M}
owned = set()
def event(cid, eid, typ, scope, outcome, evidence):
    events.append(dict(event_id=cid, statement_id=eid, date='2026-11-30', who=model, type=typ, scope=scope, outcome=outcome, evidence=evidence))
    return cid

for n, (l, kind, statement) in enumerate(envs, 1):
    for j, eid in enumerate(M[l]['ids'], 1):
        owned.add(eid)
        if eid not in ix:
            require(eid.startswith('N:'), 'Unregistered inherited ID: '+eid)
            r = {f:'' for f in inf}
            r.update(item_id=eid, source_run='VOL_III_B_CRYSTALS', source_file=f'papers/{paper}/{stem}.tex', kind=kind, statement_short=statement, series='Cohomology and motives, II: crystals, the de Rham complex and descent', recorded_checks='Locally registered supporting environment; no supplied E:id invented.')
            inv.append(r); ix[eid] = r
        r = ix[eid]
        item_scope = extras_by_id[eid]['checked_scope'] if eid in extras_by_id else M[l]['scope']
        cid = event(f'{prefix}{n:02}-{j:02}-T', eid, 'used and rechecked in this run' if kind=='definition' else 'targeted proof check', item_scope, 'Pass at the exact represented final scope, using the qualified classical inputs in SOURCES.md. No whole-publication or unavailable historical-proof certification.', 'audits/root/VOL_III_B_CRYSTALS_weak_formal_final_approval.json ; '+a['expert_record']+' ; '+rootpost+f' ; papers/{paper}/{stem}.tex'+(' ; '+boundary_insertion if l in scope_overrides or l=='lem-wf-dense-open-full-faithfulness' else ''))
        cids = [cid]; checks[l].append(cid)
        if l in ind:
            evidence, qualification = ind[l]
            cid = event(f'{prefix}{n:02}-{j:02}-I', eid, 'independent re-proof', 'Same-model proof-exposure-independent reconstruction supplying this represented scope. '+qualification+' Multiple inherited IDs may cite this one reconstruction; they are not additional independent reviews.', 'Passed with the exposure and dependency qualifications in the unchanged freezes and separate comparisons.', evidence+' ; '+rootpost+' ; '+a['expert_record'])
            cids.append(cid); checks[l].append(cid)
        r.update(paper=paper, printed_label=nums[l][0]+' ['+l+']', state='printed-standard-definition' if kind=='definition' else 'printed-checked', your_check=join(r['your_check'],*cids), check_outcome='Complete at exact represented printed scope. '+item_scope)
        r['credited_to'] = join(r['credited_to'], M[l]['credit'])
        r['notes'] = join(r['notes'], 'Paper09 final gates closed; older pending frontiers are historical. No higher-degree, full-topos, unrestricted boundary or rationalized-integral equality is inferred.')
        if l in scope_overrides:
            r['notes'] = join(r['notes'], 'Final printed statement strictly strengthens the inherited E hypotheses; original statement text and historical checks are preserved.', 'Frozen inherited scope: '+M[l]['inherited_scope'])
        if j > 1:
            r['merged_into'] = join(r['merged_into'], M[l]['ids'][0])
            rel = next((x['relation'] for x in extras if x['item_id']==eid), '')
            if rel == 'full normalized statement identity':
                r['same_as'] = join(r['same_as'], M[l]['ids'][0])
            r['notes'] = join(r['notes'], rel+'; original historical proof scope preserved.')

# Additional rows keep their exact relation; the three wider mathematical claims remain open.
for n, x in enumerate(extras, 1):
    eid = x['item_id']
    if eid in owned or eid not in ix:
        continue
    r = ix[eid]; owned.add(eid)
    cid = event(f'{prefix}CTX-{n:02}', eid, 'carried as background without fault found' if x['category'] in ['known background antecedent','known calculation','definition/background'] else 'documentary classification', x['checked_scope'], x['relation']+'. '+x['remaining_scope_or_gate'], 'audits/crystalline/VOL_III_B_CRYSTALS_weak_formal_support_report.md ; audits/crystalline/VOL_III_B_CRYSTALS_weak_formal_support_extra_id_map.tsv')
    r['your_check'] = join(r['your_check'], cid)
    r['notes'] = join(r['notes'], 'Paper09 scope disposition: '+x['checked_scope']+' '+x['remaining_scope_or_gate'])
    if x['category'] == 'adjacent ordinary-infinitesimal theorem':
        r['check_outcome'] = x['remaining_scope_or_gate']+' Prior independent/source gates unchanged; not subsumed by paper09.'
    elif eid.endswith('DOC:dense-open-successor'):
        r['state'] = 'documentary-successor-exact-statement-unrecovered'
        r['check_outcome'] = x['remaining_scope_or_gate']
    elif x['category'] == 'dossier assessment':
        r['state'] = 'scope-classified-partial-or-known'
        r['check_outcome'] = x['checked_scope']+' '+x['remaining_scope_or_gate']
        r['paper'] = paper+' (exact partial scope; wider programme separate)'
    else:
        r['state'] = 'known-background-cited' if x['category'] in ['known background antecedent','known calculation','definition/background'] else 'documentary-provenance-classified'
        r['check_outcome'] = x['checked_scope']+' '+x['remaining_scope_or_gate']
        r['paper'] = paper+' (context; no separate theorem)'

# Correct inherited SOURCE excerpt corruption while preserving its old text in the audit table.
_, fixes = read(W/'audits/crystalline/VOL_III_B_CRYSTALS_weak_formal_support_source_offset_corrections.tsv')
for x in fixes:
    ix[x['item_id']]['statement_short'] = 'Historical source-use record for '+x['actual_statement_id']+': '+x['actual_scope']+' Outcome: '+x['actual_outcome']
    ix[x['item_id']]['notes'] = join(ix[x['item_id']]['notes'], 'Inherited excerpt offset corrected from exact keyed row '+x['correct_row']+' in '+x['correct_source']+'; original excerpt retained in source_offset_corrections.tsv.')
# Validate every known late input before mutating inventory, events or workbench.
bibs = re.findall(r'\\bibitem\[[^]]+\]\{([^}]+)\}', t)
bib_path = P/(stem+'_references.bib')
source_register = P/'SOURCES.md'
require(bib_path.is_file() and source_register.is_file(), 'Missing bibliography/source companion')
bib = bib_path.read_text()
bib_keys = re.findall(r'^@\w+\{([^,]+),', bib, re.M)
require(len(bibs) == len(set(bibs)) == 28, 'Printed bibliography must have 28 unique keys')
require(bib_keys == bibs, 'Companion bibliography keys/order differ from the printed bibliography')
require(set(labels) <= set(nums), 'Auxiliary file lacks a printed environment label')
for file in [source_register, bib_path, P/(stem+'.aux')]:
    rel = file.relative_to(W).as_posix()
    require(a['ancillary_sha256'].get(rel) == sha(file), 'Unapproved ancillary file: '+rel)
build = json.loads((P/(stem+'_build_check.json')).read_text())
require(build['pages'] == a['pages'] and build['pages'] > 0, 'Build/approved page count differs')
require(build['overfull_boxes'] == 0 and build['undefined_references'] is False,
        'Build still has overflow or undefined references')
require(max(int(nums[l][1]) for l in labels) <= build['pages'], 'Auxiliary page numbers exceed PDF page count')
cf, cross = read(W/'CROSSWALK.tsv')
hf, hist = read(W/'VOL_III_B_CRYSTALS_historical_checks.tsv')
qf, qs = read(W/'QUESTIONS.tsv')
search = json.loads((W/'audits/crystalline/VOL_III_B_CRYSTALS_weak_formal_support_search_log.json').read_text())
_, literature = read(W/'audits/crystalline/VOL_III_B_CRYSTALS_weak_formal_support_literature_log.tsv')
require({'source_key', 'opened_scope', 'comparison'} <= set(literature[0]), 'Literature schema mismatch')
require(isinstance(search.get('batches'), list), 'Search-log schema mismatch')
require(len(fixes) == 7, 'Expected seven source-offset corrections')
require(all(set(M[l]['ids']) <= owned for l in labels), 'Printed ID not owned by filing')
require(all(eid.startswith(('E:', 'N:')) for l in labels for eid in M[l]['ids']), 'Unknown registry namespace')
require(len({r['event_id'] for r in events}) == len(events), 'Duplicate check-event IDs')
bp = W/'VOL_III_B_CRYSTALS_references.bib'
global_bib = re.sub(r'(@\w+\{)([^,]+)', lambda m:m[1]+'WF_'+m[2], bib)
series_bib = replace_reference_block(bp.read_text(), global_bib)

# The final approval explicitly lists every evidence record to package.
# Fields: path, sha256; generated_audit_record=true additionally permits a
# generated metadata receipt outside W. External primary-source bytes are excluded.
evidence_files = {}
for item in a['evidence_files']:
    file = Path(item['path'])
    if not file.is_absolute():
        file = W/file
    file = file.resolve()
    require(file.is_file() and sha(file) == item['sha256'], 'Evidence hash/path mismatch: '+str(file))
    try:
        rel = file.relative_to(W)
    except ValueError:
        require(item.get('generated_audit_record') is True and file.suffix in {'.json', '.md', '.tsv'},
                'External evidence is not an approved generated audit record: '+str(file))
        destination = Path('checks/external_records')/file.name
    else:
        require(rel.parts[0] == 'audits', 'Evidence record must be under audits: '+str(file))
        destination = Path('checks')/rel
    boundary_freeze_type = (file.parent == (W/'audits/boundary_scope').resolve()
        and file.name.startswith(('VOL_III_B_CRYSTALS_boundary_scope_blind_', 'VOL_III_B_CRYSTALS_boundary_final_visual_'))
        and file.suffix in {'.txt', '.sha256'})
    require(file.suffix in {'.md', '.json', '.tsv', '.tex', '.py', '.patch'} or boundary_freeze_type,
            'Unsupported evidence-record type')
    require(file not in evidence_files, 'Duplicate evidence declaration: '+str(file))
    evidence_files[file] = destination
required_records = [rootproof, rootpost, A1, B23, C1A3, boundary_proof, boundary_comparison, boundary_insertion, boundary_integration, a['expert_record'], a['visual_record']]
for record in required_records:
    file = Path(record)
    file = file.resolve() if file.is_absolute() else (W/file).resolve()
    require(file in evidence_files, 'Approval references unlisted package evidence: '+str(file))
# Preserve every frozen weak-formal and paper09 record, including expert deltas;
# globs verify completeness of the explicit list rather than deciding what to copy.
for folder in ['root', 'formal', 'descent', 'crystalline', 'boundary_scope']:
    patterns = ['VOL_III_B_CRYSTALS_weak_formal*', 'VOL_III_B_CRYSTALS_paper09*']
    if folder == 'formal':
        patterns.append('VOL_III_B_CRYSTALS_boundary_scope_comparison*')
    if folder == 'boundary_scope':
        patterns = ['VOL_III_B_CRYSTALS_boundary_scope_blind_*', 'VOL_III_B_CRYSTALS_boundary_final_visual_*']
    for pattern in patterns:
        for file in (W/'audits'/folder).glob(pattern):
            allowed_type = file.suffix in {'.md', '.json', '.tsv', '.tex', '.py', '.patch'} or (folder == 'boundary_scope' and file.suffix in {'.txt', '.sha256'})
            if file.is_file() and allowed_type and file.name != 'VOL_III_B_CRYSTALS_weak_formal_final_approval.json':
                require(file.resolve() in evidence_files, 'Scoped record absent from explicit evidence list: '+str(file))
    for file in (W/'audits'/folder/'logs').glob('VOL_III_B_CRYSTALS_weak_formal*freeze*.json'):
        require(file.resolve() in evidence_files, 'Scoped freeze absent from explicit evidence list: '+str(file))
# The expert freeze links a generated review-input receipt outside the work tree.
for file in list(evidence_files):
    if file.name == 'VOL_III_B_CRYSTALS_paper09_expert_review_freeze.json':
        review = json.loads(file.read_text())
        receipt = Path(review['current_inputs']).resolve()
        require(receipt in evidence_files, 'Expert review input receipt is not packaged')
approval_path = (W/'audits/root/VOL_III_B_CRYSTALS_weak_formal_final_approval.json').resolve()
evidence_files[approval_path] = Path('checks')/approval_path.relative_to(W)
require(len(set(evidence_files.values())) == len(evidence_files), 'Evidence destination collision')
v = W/'workbench/work/pending-weak-formal/v1'
for suffix, expected in [('.tex', a['tex_sha256']), ('.pdf', a['pdf_sha256'])]:
    filed = v/(stem+suffix)
    require(not filed.exists() or sha(filed) == expected,
            'Different manuscript already filed as v1; use an explicitly reviewed new version')

write(W/'VOL_III_B_CRYSTALS_inventory.tsv', inf, inv)
write(W/'CHECK_EVENTS.tsv', ef, events)
cross = [r for r in cross if r['paper'] != paper]
for l, kind, statement in envs:
    cross.append(dict(paper=paper, paper_label=l, ledger_ids=' ; '.join(inherited_ids(M[l]['ids'])), check=' ; '.join(checks[l]), stacks='none', credit=join(record_credit(l), 'Exact classical ingredient tags are cited in the text and SOURCES.md.')))
write(W/'CROSSWALK.tsv', cf, cross)

build.update(visual_inspection=a['visual_record'], expert_reading='Complete', newcomer_reading='Complete', source_sha256=a['tex_sha256'], pdf_sha256=a['pdf_sha256'])
(P/(stem+'_build_check.json')).write_text(json.dumps(build, indent=2)+'\n')
pages = build['pages']
(P/'BUILD.md').write_text(f'''# Build paper09

Standalone source: {stem}.tex. Engine: pdfLaTeX, TeX Live standard packages. No external local input or source download is needed to build the delivered paper.

```
pdflatex -interaction=nonstopmode -halt-on-error {stem}.tex
pdflatex -interaction=nonstopmode -halt-on-error {stem}.tex
```

From the deliverable root, the recorded environment fallback and three-pass build is:

```
python code/VOL_III_B_CRYSTALS_build.py papers/{paper}/{stem}.tex
```

Build the delivered TeX directly. The initial preparation program is provenance and must not overwrite the final source. Final: {pages} pages, {len(envs)} formal environments, seven lettered main theorems, {len(nums)} labels, 28 verified bibliography entries, zero overfull boxes and zero undefined references. Every final page inspected; complete expert and newcomer readings passed. Exact hashes and exposure-qualified proof gates are in the approval record.

The proof is analytical. No essential computation certificate is claimed or omitted. The inherited record-editing program is not a mathematical checker and was not run against the base archive.
''')
abstract = re.search(r'\\begin\{abstract\}(.*?)\\end\{abstract\}', t, re.S)[1].strip()
(P/(stem+'_deposit.md')).write_text('''# Deposit sheet

**Title:** Integral and rational cohomology of Grothendieck's weak-formal site.

**Status:** Complete standalone manuscript prepared for filing; no external publication or repository write. No permanent number is assigned in the inherited deposit, and none is invented. Author line empty. CC0 1.0.

**Subject:** p-adic cohomology, weak formal geometry and ordinary infinitesimal descent. **MSC2020 suggestions:** 14F30, 14F40, 14F20. **Keywords:** weak formal site; integral cohomology; dagger algebra; rigid cohomology; ordinary infinitesimal torsor; strict normal crossings; divisible torsion.

## Abstract

'''+abstract+f'''

## Opening requirements

| Requirement | Location |
|---|---|
| Named question and title | Title, abstract first sentence and §1: Grothendieck cote 7, sheets 17–18, scans 18–19 |
| Full principal assertions | §1, Theorems A–G, including exact site, coefficients, base, boundary and extra étale hypotheses |
| Meaning and importance | §1: failure of the two integral tests; rational recovery; finite integral image and boundary invariance |
| Exact prior credit | §1 Earlier results; Meredith, Ogus, Berthelot, Caro–D'Addezio and other precise inputs throughout |
| Current context | §1: Arabia–Mebkhout, Zhang, Ertl–Shiho, ESS, convergent stacks, Grammatica and the bornological comparison; exact categories kept distinct |
| Scope | §1 and final Scope and remaining questions; degree-two cokernel and broader boundary questions are explicit |
| Proof overview | §2 before all proofs |
| Method and evidence | Closing note; same-model reconstructions, historical Claude max scopes, no human check, CC0 and both repository links |

The final paper has {pages} pages, {len(envs)} formal environments, seven lettered principal theorems and 28 verified bibliography entries. It prints both rational-detection arguments, both proper-effectivity arguments, the ordinary proper strict-SNC proof, the global-rational strict-SNC proof, the full smooth-component local-extension proof, both finiteness arguments and the two elliptic de Rham calculations where they add information. Every proof has been checked in full at its stated scope. Independent reproofs are same-model and proof-exposure-independent, with their exact inputs recorded. The first root A1 enlargement route failed admissibility and remains rejected in its unchanged freeze; a new complete finite-Artin reconstruction supplies that independent gate. Root boundary/alteration repairs are separately distinguished from the subsequent unexposed C1/A3 reconstruction and the fresh stronger-scope boundary reconstruction. The latter assumes five explicit checked inputs and is compared after its independent freeze; its source-exposed comparison is not a second independent proof. No certificate substitutes for an analytical proof.

AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026. Selected coefficient/elliptic checks by Claude Opus 5.5 (Anthropic), effort max, 21–23 November 2026 retain their original limitations. These do not certify the later general finiteness or broadened boundary claims. No human verification. All external originals are cited and excluded from the deliverable.
''')

# Bibliographic keys are paper-prefixed in the series-wide companion.
bp.write_text(series_bib)

v = W/'workbench/work/pending-weak-formal/v1'
(v/'checks').mkdir(parents=True, exist_ok=True)
for name in [stem+'.tex',stem+'.pdf',stem+'_build_check.json',stem+'_deposit.md',stem+'_references.bib','SOURCES.md','BUILD.md']:
    shutil.copy2(P/name, v/name)
statement_rows = []
for n, (l, kind, statement) in enumerate(envs, 1):
    statement_rows.append(dict(permanent_tag='', provisional_tag=f'VOL_III_B_CRYSTALS.weak_formal.{n:03d}', paper_label=l, printed_number=nums[l][0], printed_page=nums[l][1], statement_tex=statement, proof=proofs.get(l,'Complete proof or explanation adjacent to '+nums[l][0]+' in the standalone source.'), ledger_ids=' ; '.join(inherited_ids(M[l]['ids'])), local_item_ids=' ; '.join(local_ids(M[l]['ids'])), checks=' ; '.join(checks[l]), credit=record_credit(l)))
write(v/'STATEMENTS.tsv', list(statement_rows[0]), statement_rows)
write(v/'CHECK_EVENTS.tsv', ef, [r for r in events if r['statement_id'] in owned])
write(v/'HISTORICAL_CHECKS.tsv', hf, [r for r in hist if r['eid'] in owned])
evidence_index = []
for original, destination in sorted(evidence_files.items(), key=lambda item:str(item[0])):
    target = v/destination
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(original, target)
    evidence_index.append(dict(source_record=str(original), workbench_record=destination.as_posix(), sha256=sha(original)))
write(v/'EVIDENCE_INDEX.tsv', ['source_record', 'workbench_record', 'sha256'], evidence_index)
(v/'checks/README.md').write_text('Read immutable freezes together with the separately dated comparisons and insertion checks. The failed first root A1 proof remains rejected; it is not relabelled independent success. The later finite-Artin route is a new unexposed proof. Root C1/A3 exposed repairs, the later unexposed C1/A3 proof and the fresh finite smooth-component boundary reconstruction are distinct events. The fresh boundary comparison is source-exposed; its five supplied black boxes are not independently re-proved by that worker. General dense-open full faithfulness is separately sourced and does not imply arbitrary-boundary essential surjectivity. Historical ledger rows, original paper events and original Claude rows overlap and must not be added as independent reviews. Exact source scopes and external hashes are recorded; originals are not copied. No computational certificate is needed for these analytical proofs.\n')
(v/'FILING.md').write_text('Format 1 prepared version; permanent number/tags pending central filing. No external upload. Every formal statement has an exact source label, proof locator, provisional identifier and scoped checks. Original classical results retain their credit. Manifest excludes itself.\n')
(v/'MANIFEST.sha256').write_text(''.join(sha(f)+'  '+f.relative_to(v).as_posix()+'\n' for f in sorted(v.rglob('*')) if f.is_file() and f.name!='MANIFEST.sha256'))

qi = {r['question_id']:r for r in qs}
qspec = {
 'Q:dossier-cristaux-descentes-mp-sa15-67':('literal integral tests refuted; exact degree-one repair proved','A/Gm and supersingular elliptic counterexamples refute the literal flat no-PD site tests integrally, including tensoring cohomology. Rational coefficient H1 is rigid; other altered sites/bases and higher degrees remain separate.','Theorems A–G; §16'),
 'Q:dossier-cristaux-descentes-mp-sa15-76':('known result cited and verified','Canonical integral MW lift and map independence in all degrees is Ertl–Sprang Proposition 2/Lemma 3, with Proposition 1 homotopy. No weak-site or finiteness conclusion is inferred.','§1 Earlier results'),
 'Q:dossier-cristaux-descentes-mp-sa15-77':('integral MW finiteness refuted in literature; weak-site H1 repair proved','Ertl–Shiho supplies nonfinite torsion-free integral MW examples. Theorem D proves finite weak-site structural H1, a different group. Full rational duality, Kunneth, trace and relative-coefficient programme remain separate.','Theorem D; §1 Earlier results'),
 'Q:weak-formal-higher-rational-cohomology':('open at an exact detector/descent gate','Degree-one detection does not prove higher acyclicity of multiple-lift sheaves or a full de Rham comparison. P1 has an injected K with exact cokernel Q; Q=0 is not established.','Proposition 13.1; §16'),
 'Q:weak-formal-integral-boundary':('proved for finite unions of smooth effective Cartier divisors','Every smooth separated finite-type ambient over perfect k, all dimensions and all primes; no properness, connectedness, transversality or global lift. Singular irreducible components, arbitrary closed boundaries and merely etale-locally split components remain unasserted.','Theorem G'),
 'Q:weak-formal-coefficient-limit':('proper ordinary comparison proved; general same-site equality refuted','Proper ordinary-infinitesimal inverse limit equals integral H1. Same-site coefficient limit has exact Tate-module cokernel. Affine-line compatible classes and K/W in H2 refute a general equality.','Theorems E–F; Corollary 1.3'),
 'Q:weak-formal-integral-image':('finite image and smooth-component boundary invariance proved; full identification open','Integral H1 is finite free and injects into rigid H1, with equal image under restriction across a finite union of smooth divisors on any smooth separated finite-type ambient. The extra etale formula retains algebraically closed k and a smooth proper lift. The integral group need not span rigid H1; no general complete image formula is proved.','Theorems C–D, G; §16')
}
for qid, (state, gate, lab) in qspec.items():
    if qid not in qi:
        r = {k:'' for k in qf}; r.update(question_id=qid, question=qid.split(':',1)[1], source=f'papers/{paper}/{stem}.tex'); qs.append(r); qi[qid]=r
    qi[qid].update(state=state, gate=gate, paper=paper, printed_label=lab)
write(W/'QUESTIONS.tsv', qf, qs)

block('OPEN_DECISIONS.md','D016 — weak-formal site','''## D016 — weak-formal site, comparisons and independent repairs

Paper09 consolidates the latest exact weak-formal manuscript, four mathematical SA15 antecedents and the separately identified CP45 elliptic alias. Broader ordinary-infinitesimal all-degree claims DE-inf, DE-intrinsic-nerve and DE-R10 are not subsumed. The documentary dense-open successor has no recoverable exact statement/proof and is not upgraded to the finite smooth-component boundary theorem or to arbitrary-dense-open object extension. Seven inherited SOURCE excerpt offsets and a spurious CP45 elliptic-to-C-RD14 dependency are preserved with explicit corrections. No supplied E:id is fabricated.

Across the whole series, CROSSWALK.tsv retains its required six columns and one row per printed labelled statement. The ledger_ids column contains only the inherited ledger's own E: IDs, separated by ` ; `; it is empty when a statement has no inherited identity. N: identities remain in the local inventory and CHECK_EVENTS and are stated explicitly in crosswalk credit. Prepared workbench STATEMENTS.tsv tables retain E: values in ledger_ids and put N: values in a separate local_item_ids column. Existing mixed cells are normalized by a metadata-only correction with the corresponding own-file manifests regenerated. No E: ID is invented, and this normalization adds no mathematical check, proof credit, or PDF rebuild.

The literal flat weak-formal site, its integral structural group, its rationalization, and the rational structural-coefficient group are separate objects. Meredith's rational globalization, Ogus's properly qualified infinitesimal/etale theorem, Arabia–Mebkhout's different site, Zhang's different enlargements, ESS's full rigid lattice and the other precise prior results keep their credit. No priority claim is inferred from a negative search. Known affine acyclicity is cited, not redundantly reproved. The inherited proper geometrically connected strict-SNC theorem remains recorded at its original scope. The final theorem strictly strengthens it at the same printed label to a finite union of globally smooth effective Cartier divisors on any smooth separated finite-type ambient, with no transversality or connectedness requirement. The first image equalities broaden explicitly. Proper ordinary comparison, proper-curve results and the extra etale formulas retain their hypotheses. The general dense-open lemma is full faithfulness only; no arbitrary-boundary essential surjectivity is claimed.

The first root rational reproof failed because its universal enlargement had a free special-fibre variable and was not an allowed test. Its freeze remains unchanged and rejected. A separate unexposed reconstruction supplied the complete finite-Artin detector and exact integral finite-jet congruence. Root's boundary extension/gluing and alteration pullback were repaired after exposure and are recorded as such; an additional unexposed C1/A3 reconstruction supplies its independently verified scope. The separately frozen stronger boundary reconstruction and its source-exposed comparison supply the full finite-union gate, with their five supplied inputs and exact exposure limits preserved. Useful distinct detectors, proper-effectivity methods, boundary/finiteness arguments and elliptic calculations are printed in full. Every source/reader/page gate closes before filing; no publication is performed.
''')
block('DICTIONARY.md','weak-formal-structural-coefficients','''## weak-formal-structural-coefficients

For the flat weak-formal nilpotent-test site in Grothendieck cote 7, sheets 17–18, rational structural-sheaf H1 recovers the classical rigid theory, while integral structural H1 is a finite free submodule that can have strictly smaller rank. The difference is visible on Gm: its integral group vanishes and its rational coefficient group is the logarithmic K. A supersingular characteristic-three elliptic curve refutes the integral proper de Rham test, even modulo torsion. Proper integral H1 is instead the compatible ordinary-infinitesimal H1 system; the stated constant-etale interpretation has additional hypotheses.

All finite ordinary diagonal orders remove logarithmic residues and negative principal parts. The ordinary finite-level proof retains proper effectivity and proves the proper strict-SNC subcase. A separate global-rational residue proof retains its strict-SNC scope. Local extension on an actual lifted smooth pair, unique extension of gluing arrows and finite iteration prove invariance across a finite union of globally smooth divisors on any smooth separated finite-type ambient; their intersections need not be transverse. Full faithfulness on a general dense open is a separately justified prescribed-arrow assertion, not arbitrary-boundary object extension. The alteration argument supplies the second finiteness proof. Integral finite-level data need not be weakly effective on nonproper schemes: explicit power sums give compatible infinite-rank families on A1 and an injected direct sum of K/W in its integral H2. This is a coefficient/descent statement on schemes over Witt rings, not a lambda-ring, motivic or weight theorem. Full rational higher-degree comparison, the exact P1 H2 cokernel and a complete general integral-image formula remain open at the printed gates.
''')
block('VOL_III_B_CRYSTALS_notation_sheet.md','Weak-formal paper09','''## Weak-formal paper09

| Earlier notation | Paper09 notation | Convention |
|---|---|---|
| weak/no-PD site | C_X | affine open U, flat separated integral dagger B, B/pB onto O(U) with nilpotent kernel; weak-Zariski coverings |
| W,K,W_n | W(k),W(k)[1/p],W/p^nW | k perfect; constant W_n(k) sheaf distinguished by underlining |
| rational coefficients | O[1/p] | not H1(O) tensor K |
| weak tensor | dagger-completed tensor | ordinary diagonals, not divided-power diagonals |
| u(a0,a1) | a1*s−a0*s | additive torsor sign; first diagonal derivative gives the one-form |
| D_nu | coordinate Hasse–Taylor coefficient | all ordinary orders, including mod-p^n coefficients |
| rho_n | finite ordinary-diagonal reduction | target ordinary infinitesimal H1, no divided powers |
| SNC | stated Zariski-local etale coordinate definition | retained scope of the older subcase proofs |
| smooth-component boundary | finite union of globally smooth effective Cartier divisors | main G allows nontransverse intersections and any smooth separated finite-type ambient; no singular irreducible component or merely etale-local splitting claim |
| E_R,Q_n | Laurent coefficient completion/double-negative principal parts | auxiliary algebra only, not new site objects |

All formal labels use the unique -wf- namespace; main assertions are A–G. The literal archive test is cote 7, sheets 17–18, scans 18–19. Grothendieck's published PD proposal is a different convention. The arithmetic SpecFp example explains why the extra constant-etale formula is not silently extended to every perfect field.
''')
lit = '## Paper09 bounded priority and source comparison\n\n30 November 2026. Exact search batches and scopes follow; negative hits are not a novelty proof.\n\n'
lit += '\n'.join('- '+json.dumps(x,ensure_ascii=False) for x in search.get('batches',[]))+'\n\n'
lit += '\n'.join('- '+x['source_key']+': '+x['opened_scope']+'. '+x['comparison'] for x in literature)
lit += '\n\nAdditional boundary-scope context: audits/root/VOL_III_B_CRYSTALS_weak_formal_boundary_scope_searches.json records a bounded two-engine check while studying the nonproper strict-SNC consequence. It supplies no priority proof, no theorem from snippets and no additional bibliography key. The finite-union scope rests on the separately frozen proof and comparison, not on negative search results.\n'
lit += '\n\nAll exact original hashes, versions, retrieval outcomes and reading limits are in the formal/crystalline source manifests and paper09 SOURCES.md. The source/audit files preserve primary bytes outside the deliverable.\n'
block('LITERATURE.md','Paper09 bounded priority and source comparison',lit)
block('workbench/README.md','pending-weak-formal/v1',f'`work/pending-weak-formal/v1` contains paper09: {pages} pages, {len(envs)} formal statements, 28 verified references, all complete alternative proofs, scoped independent freezes and repairs. Permanent filing identifier pending.')
block('VOL_III_B_CRYSTALS_series_deposit.md','09_weak_formal',f'## 09_weak_formal — complete\n\nIntegral and rational cohomology of Grothendieck\'s weak-formal site. {pages} pages, {len(envs)} formal environments, seven main theorems, 28 verified references. Reader placement: ordinary/crystalline foundations and coefficient-sensitive cohomology, after paper08. Prepared workbench version pending-weak-formal/v1. No identifier invented; no external publication.')
now = datetime.now(timezone.utc).isoformat()
summary = f'''## {now} — Paper09 completed

The final weak-formal manuscript has {pages} pages, {len(envs)} formal environments, seven lettered main theorems, 28 verified references and zero overfull/undefined entries. All main proofs have scoped statement-only reconstructions; every printed proof was checked whole. Complete expert/newcomer readings and every final page inspection pass. The failed root enlargement route, separate finite-Artin replacement, exposed boundary/pullback repairs and later unexposed C1/A3 verification remain distinct. The useful detectors and proper-effectivity/finiteness arguments are printed. Boundary proofs retain their exact scopes: ordinary proper strict-SNC, global-rational strict-SNC, and local extension with finite iteration for the full smooth-component theorem. The original E-item hypotheses are preserved as provenance under explicit strict-strengthening overrides. Source and historical credits preserve the exact prior theory and check limits. Final TeX SHA256 {a['tex_sha256']}; PDF SHA256 {a['pdf_sha256']}.

The 44 current source IDs, four exact SA15 antecedents and CP45 elliptic alias are consolidated; supporting unindexed environments receive local N:identities. Wider DE-inf/DE-intrinsic-nerve/DE-R10 assertions, the unrecovered dense-open successor and broader dossier questions are not silently closed. Seven source-offset errors are corrected with originals preserved. No essential computation certificate is needed for these analytical proofs. Standalone build/deposit/source companions, crosswalk, questions and workbench manifest are complete before another manuscript begins.
'''
block('LEDGER.md','Paper09 completed',summary)
block('VOL_III_B_CRYSTALS_report.md','Paper09 completed',summary)
print(json.dumps(dict(paper=paper,pages=pages,formal_environments=len(envs),main_theorems=7,bibliography=len(bibs),inventory_rows=len(inv),owned_ids=len(owned),paper_events=sum(r['event_id'].startswith(prefix) for r in events),workbench=str(v.relative_to(W)))))
