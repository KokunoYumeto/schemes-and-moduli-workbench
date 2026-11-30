#!/usr/bin/env python3
"""Apply only the approved post-seal native presentation repairs.

The original 53-file seal is an immutable input. Unchanged units are
referenced by original path; changed units are written in this sibling.
No central record, home, manuscript, accepted unit, or tag is written.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv
import difflib
import hashlib
import json
import re
import stat
import textwrap

OUT = Path(__file__).resolve().parent
ORIGINAL = OUT.parent / 'VOL_III_D_SCHEMES_19_native_exports'
ROOT = OUT.parents[3]
P = 'VOL_III_D_SCHEMES_19_'
digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
manifest = ORIGINAL / (P + 'native_SHA256SUMS.txt')
assert digest(manifest) == 'b34212123b55e167b5fc39e2fc8789fc2076cdd3de6f69658f07cf43b17c9aef'
for line in manifest.read_text().splitlines():
    expected, name = line.split('  ', 1)
    file = ORIGINAL / name
    assert digest(file) == expected
    assert stat.S_IMODE(file.stat().st_mode) == 0o444
source = ROOT / 'papers/19_equivariant_cohomology' / (P + 'equivariant_cohomology.tex')
assert digest(source) == 'f69fa49d2171bd4457001b45a4821950c5a0cdd42b67a8cea4962afc59528471'
original_mapping = json.loads((ORIGINAL / (P + 'native_mapping.json')).read_text())
texts = {u['native_label']: (ORIGINAL / u['staged_file']).read_text() for u in original_mapping}
before = dict(texts)
changes = []

def replace(label, old, new, code, reason):
    assert texts[label].count(old) == 1, (label, code, texts[label].count(old))
    texts[label] = texts[label].replace(old, new)
    changes.append({'change_id': code, 'native_label': label, 'reason': reason,
                    'before': old, 'after': new})

replace('proposition-equivariant-first-resolution',
        'There is a natural identification\n',
        'Under the same condition \\textup{(I)}, there is a natural identification\n',
        'I-RHOM', 'Repeat the inherited (I) for the derived-Hom clause while retaining the unconditional resolution clause.')
replace('lemma-equivariant-relative-Ext',
        'The two propositions identify the two derived Hom\n',
        'Propositions~\\ref{proposition-equivariant-first-resolution} and\n'
        '\\ref{proposition-equivariant-second-resolution} identify the two derived Hom\n',
        'EXT-PREREQUISITES', 'Replace manuscript adjacency by explicit native prerequisite references.')
replace('lemma-equivariant-injectives',
        '\\begin{proof}\nChoose a monomorphism',
        '\\begin{proof}\nBy Lemma~\\ref{lemma-equivariant-exact-nerves}, $\\mathcal{A}$ is\n'
        'abelian and $U$ is exact. Choose a monomorphism',
        'INJECTIVES-EXACT', 'Name the unconditional abelian-category and exact-forgetful prerequisite.')

removed_anchors = []
for label in ('lemma-equivariant-mixed-model', 'lemma-equivariant-telescope'):
    start = texts[label].index('For an exact functor $\\Phi$ between the categories below, the\n')
    marker = 'limit in $\\operatorname{Fun}(\\Delta,\\mathbf{Ab})$, not a limit of Ext groups.\n'
    end = texts[label].index(marker, start) + len(marker)
    block = texts[label][start:end]
    anchors = re.findall(r'\\label\{([^}]+)\}', block)
    for anchor in anchors:
        for other, other_text in texts.items():
            assert not re.search(r'\\(?:ref|eqref)\{' + re.escape(anchor) + r'\}', other_text), (anchor, other)
    removed_anchors.extend(anchors)
    replace(label, block, '', 'REMOVE-UNUSED-MAPS-' + label,
            'Remove unused ORD/KAPPA context; raw NI is only asserted to be a derived mixed model under (I). Every removed anchor has zero references in all 22 original units.')

old_ord = ('For an exact functor $\\Phi$ between the categories below, the\n'
           'canonical derived Hom comparison is represented, using a\n'
           'bounded-below injective representative $I$ of $F$ and an injective\n'
           'replacement $\\Phi I\\to J$, by\n')
new_ord = ('For an exact functor $\\Phi:\\mathcal{A}\\to\\mathcal D$, where\n'
           '$\\mathcal D$ is an abelian category with enough injectives, the\n'
           'canonical derived Hom comparison for $E\\in D(\\mathcal{A})$ and\n'
           '$F\\in D^+(\\mathcal{A})$ is represented using a bounded-below\n'
           'injective representative $I$ of $F$ and a bounded-below injective\n'
           'replacement $\\Phi I\\to J$ by\n')
for label in ('proposition-equivariant-mixed-bounded', 'proposition-equivariant-unbounded-first',
              'theorem-equivariant-ordinary-Hom', 'theorem-equivariant-mixed-Hom',
              'theorem-equivariant-bounded-images', 'theorem-equivariant-slice-actions'):
    replace(label, old_ord, new_ord, 'ORD-TYPING-' + label,
            'Bind the target category, functor, variables, and bounded-below replacement in the canonical-map definition.')

for label in ('lemma-equivariant-mixed-model', 'proposition-equivariant-mixed-bounded',
              'proposition-equivariant-unbounded-first'):
    start = "For a complex $A'$ in $\\mathcal{B}^{\\mathrm o}$ and a complex $B'$ in\n"
    new = ('Write $\\mathcal{C}=\\operatorname{Fun}(\\Delta,\\mathbf{Ab})$ for\n'
           'the category of cosimplicial abelian groups.\n\n' + start)
    replace(label, start, new, 'C-DEFINITION-' + label,
            'Define the category symbol used in this standalone statement or proof.')

replace('lemma-equivariant-relative-comparison',
        'represents the nerve-induced map independently of the\nrepresentatives',
        'represents the map induced by $\\Phi$ independently of the\nrepresentatives',
        'GENERIC-PHI', 'Retain the arbitrary exact-functor scope of this generic criterion.')
replace('proposition-equivariant-mixed-bounded',
        'the map $\\kappa$ in \\eqref{equation-equivariant-mixed-bounded-kappa}',
        'The map $\\kappa$ in \\eqref{equation-equivariant-mixed-bounded-kappa}',
        'BOUNDED-CAPITAL', 'Capitalize the sentence after the independently stated hypotheses.')
replace('proposition-equivariant-mixed-bounded',
        'The augmentation $T\\to\\underline{\\mathbf{Z}}$ induces\n',
        'Let $T\\to\\underline{\\mathbf{Z}}$ be the augmented projective\n'
        'resolution in Lemma~\\ref{lemma-equivariant-derived-limit}.\n'
        'Its augmentation induces\n',
        'T-PREREQUISITE', 'Introduce the actual projective resolution before using its augmentation.')
replace('proposition-equivariant-unbounded-first',
        'For every $N$ the comparison is an isomorphism by\n',
        'Both nerves are exact and fully faithful by\n'
        'Lemma~\\ref{lemma-equivariant-exact-nerves}. For every $N$ the\n'
        'comparison is an isomorphism by\n',
        'UNBOUNDED-EXACT', 'Name the exact full-faithfulness prerequisite of the generic comparison criterion.')
replace('theorem-equivariant-mixed-Hom',
        'condition \\textup{(I)}. the\ncanonical\n',
        'condition \\textup{(I)}. The\ncanonical\n',
        'MIXED-CAPITAL', 'Capitalize the sentence after the independently stated hypotheses.')
replace('theorem-equivariant-mixed-Hom',
        'of the proposition. Its product model and\n',
        'of Proposition~\\ref{proposition-equivariant-unbounded-first}.\n'
        'Its product model and\n',
        'MIXED-PREREQUISITE', 'Name the arbitrary-first-argument proposition after splitting the shared manuscript proof.')
replace('theorem-equivariant-mixed-Hom',
        'The right side of \\eqref{equation-equivariant-mixed-kappa} is computed by\n',
        'Put $\\delta=\\sum_i(-1)^i d^i$ for the alternating coface differential.\n'
        'The right side of \\eqref{equation-equivariant-mixed-kappa} is computed by\n',
        'DELTA-DEFINITION', 'Define the differential symbol used in the product-total formula.')
replace('theorem-equivariant-bounded-images',
        'condition \\textup{(I)}. an\nobject\n',
        'condition \\textup{(I)}. An\nobject\n',
        'IMAGES-CAPITAL', 'Capitalize the sentence after the independently stated hypotheses.')
replace('theorem-equivariant-slice-actions',
        'For modules $M,F$, there is a natural convergent sequence\n',
        'For modules $M,F$, there is a natural convergent spectral sequence\n',
        'SPECTRAL-NOUN', 'Preserve the manuscript conclusion that this is a spectral sequence.')
replace('theorem-equivariant-slice-actions',
        'categories into \\eqref{equation-equivariant-actions-spectral}\n',
        'categories into \\eqref{equation-equivariant-mixed-spectral}\n',
        'SPECTRAL-PROOF-ANCHOR', 'The proof invokes Theorem C\u2019s spectral equation, not its own cloned conclusion.')

def wrap_added_lines(text):
    lines = []
    for line in text.splitlines():
        lines.extend(textwrap.wrap(line, width=79, break_long_words=False,
                                   break_on_hyphens=False) if len(line) > 79 else [line])
    return '\n'.join(lines) + '\n'

effective = []
unit_diffs = []
for old in original_mapping:
    label = old['native_label']
    text = wrap_added_lines(texts[label])
    texts[label] = text
    original_path = ORIGINAL / old['staged_file']
    changed = text != before[label]
    if changed:
        path = OUT / 'native/sites-cohomology' / (label + '.tex')
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        unit_diffs.extend(difflib.unified_diff(before[label].splitlines(True), text.splitlines(True),
                          fromfile='original/' + label + '.tex', tofile='successor/' + label + '.tex'))
    else:
        path = original_path
    row = dict(old)
    row.update({'original_staged_path': str(original_path), 'original_unit_sha256': old['unit_sha256'],
                'effective_staged_path': str(path), 'staged_file': str(path),
                'unit_sha256': digest(path), 'successor_changed': changed,
                'successor_change_ids': [c['change_id'] for c in changes if c['native_label'] == label],
                'status': 'POST-SEAL SUCCESSOR CANDIDATE; root delta review and integration acceptance are separate'})
    if label in ('lemma-equivariant-injectives', 'proposition-equivariant-unbounded-first'):
        row['native_proof_dependencies'] = row['native_proof_dependencies'] + ['lemma-equivariant-exact-nerves']
    effective.append(row)
assert sum(u['successor_changed'] for u in effective) == 12

by_label = {u['native_label']: u for u in effective}
order = []
def visit(label, trail=()):
    assert label not in trail, (label, trail)
    for dependency in by_label[label]['native_proof_dependencies']:
        visit(dependency, trail + (label,))
    if label not in order:
        order.append(label)
for unit in effective:
    visit(unit['native_label'])
def closure(label):
    found = set()
    for dependency in by_label[label]['native_proof_dependencies']:
        found.add(dependency)
        found.update(closure(dependency))
    return found

owners = {}
for label, text in texts.items():
    for anchor in re.findall(r'\\label\{([^}]+)\}', text):
        assert anchor not in owners, anchor
        owners[anchor] = label
external = set()
with (ORIGINAL / (P + 'native_references.tsv')).open() as f:
    for r in csv.DictReader(f, delimiter='\t'):
        if r['classification'].startswith('external-'):
            external.add(r['native_reference'])
references = []
for label, text in texts.items():
    statement, proof = text.split('\\begin{proof}', 1)
    for part, part_text in [('statement-and-context', statement), ('proof', proof)]:
        for command, ref in re.findall(r'\\(ref|eqref)\{([^}]+)\}', part_text):
            assert ref in owners or ref in external, (label, ref)
            owner = owners.get(ref, '')
            if ref in external:
                classification = 'external-proof-input' if part == 'proof' else 'external-context'
            elif owner == label:
                classification = 'local-definition-or-equation'
            elif part == 'proof':
                classification = 'native-proof-dependency' if ref in by_label else 'prerequisite-equation'
                assert owner in closure(label), (label, ref, owner)
            else:
                classification = 'contextual-pointer'
            references.append(dict(native_label=label, part=part, command=command,
                                   native_reference=ref, target_owner=owner, classification=classification))
    assert not any(len(line) > 80 for line in text.splitlines()), label
    assert text.count('\\begin{proof}') == 1 and text.count('\\end{proof}') == 1
    assert not re.search(r'\\(?:label|ref|eqref)\{eq-', text)
    assert not re.search(r'The two propositions|of the proposition\.|between the categories below', text)
assert len(owners) == 272 and len(removed_anchors) == 8

(OUT / (P + 'successor_mapping.json')).write_text(json.dumps(effective, indent=2, ensure_ascii=False) + '\n')
(OUT / (P + 'successor_order.json')).write_text(json.dumps(order, indent=2) + '\n')
(OUT / (P + 'successor_delta.diff')).write_text(''.join(unit_diffs))
with (OUT / (P + 'successor_references.tsv')).open('w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=list(references[0]), delimiter='\t', lineterminator='\n')
    writer.writeheader(); writer.writerows(references)
change_manifest = {
    'created_at_utc': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC'),
    'status': 'CANDIDATE; not final acceptance or build receipt',
    'original_manifest_path': str(manifest), 'original_manifest_sha256': digest(manifest),
    'source_V3_sha256': digest(source), 'generator_sha256': digest(Path(__file__)),
    'unit_count': 22, 'changed_unit_count': 12, 'unchanged_original_path_count': 10,
    'unique_anchor_count': len(owners), 'unique_equation_anchor_count': len(owners) - 22,
    'removed_unused_anchors': removed_anchors,
    'removed_anchor_references_checked_across_all_original_units': 0,
    'all_effective_references_resolved': True, 'proof_dependency_graph_acyclic': True,
    'mathematical_scope_change': False, 'sealed_input_files_changed': False,
    'central_records_homes_or_accepted_units_written': False,
    'changes': changes,
    'unit_bindings': [{k: u[k] for k in ('native_label', 'original_staged_path', 'original_unit_sha256',
                                       'effective_staged_path', 'unit_sha256', 'successor_changed')}
                      for u in effective],
}
(OUT / (P + 'successor_change_manifest.json')).write_text(json.dumps(change_manifest, indent=2, ensure_ascii=False) + '\n')
print(json.dumps({k: change_manifest[k] for k in ('unit_count', 'changed_unit_count',
      'unchanged_original_path_count', 'unique_anchor_count', 'unique_equation_anchor_count')}, indent=2))
