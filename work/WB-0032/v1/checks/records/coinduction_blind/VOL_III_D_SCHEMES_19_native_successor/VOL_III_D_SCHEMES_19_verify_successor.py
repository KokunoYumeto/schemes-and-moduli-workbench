#!/usr/bin/env python3
"""Verify effective equation transport, provenance, and the local harness.

This is a syntactic/provenance check; mathematical readings are separately
recorded as actual events. No existing accepted file is written.
"""
from pathlib import Path
import ast
import hashlib
import json
import re
import shutil
import stat

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
ORIGINAL = OUT.parent / 'VOL_III_D_SCHEMES_19_native_exports'
P = 'VOL_III_D_SCHEMES_19_'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
mapping = json.loads((OUT / (P + 'successor_mapping.json')).read_text())
order = json.loads((OUT / (P + 'successor_order.json')).read_text())
assert len(mapping) == len(order) == 22
source_path = ROOT / 'papers/19_equivariant_cohomology' / (P + 'equivariant_cohomology.tex')
source = source_path.read_text()
assert sha(source_path) == 'f69fa49d2171bd4457001b45a4821950c5a0cdd42b67a8cea4962afc59528471'
original_generator = ORIGINAL / (P + 'export_generator.py')
tree = ast.parse(original_generator.read_text())
macro_node = next(n for n in tree.body if isinstance(n, ast.Assign) and
                  any(isinstance(t, ast.Name) and t.id == 'MACROS' for t in n.targets))
macros = ast.literal_eval(macro_node.value)
def expand(t):
    t = t.replace(r'\underline\Z', r'\underline{\Z}')
    return re.sub(r'\\(' + '|'.join(sorted(macros, key=len, reverse=True)) + r')(?![A-Za-z])',
                  lambda m: macros[m[1]], t)
def block(text, label):
    i = text.index('\\label{' + label + '}')
    start = text.rfind('\\begin{', 0, i)
    env = re.match(r'\\begin\{([^}]+)\}', text[start:])[1]
    assert env in {'equation', 'align'}, (label, env)
    endmark = '\\end{' + env + '}'
    end = text.index(endmark, i) + len(endmark)
    return text[start:end]
def normalize(t):
    t = re.sub(r'\\(?:label|tag)\{[^}]+\}', '', t)
    return re.sub(r'\s+', '', t)
source_labels = re.findall(r'\\label\{(eq-[^}]+)\}', source)
source_by_suffix = {l.removeprefix('eq-').removeprefix('equivariant-'): l for l in source_labels}
assert len(source_by_suffix) == len(source_labels)
equations = []
for unit in mapping:
    path = Path(unit['effective_staged_path'])
    assert sha(path) == unit['unit_sha256']
    original_path = Path(unit['original_staged_path'])
    assert sha(original_path) == unit['original_unit_sha256']
    assert stat.S_IMODE(original_path.stat().st_mode) == 0o444
    key = unit['paper_label'].split('-', 1)[1]
    if unit['paper_label'] == 'theorem-coinduction':
        key = 'coinduction-main'
    if unit['paper_label'] == 'lemma-coinduction':
        key = 'coinduction-evaluation'
    text = path.read_text()
    prefix = 'equation-equivariant-' + key + '-'
    for label in re.findall(r'\\label\{(equation-[^}]+)\}', text):
        assert label.startswith(prefix), (label, prefix)
        old = source_by_suffix[label[len(prefix):]]
        original_expression = expand(block(source, old))
        native_expression = block(text, label)
        relation = 'identical after macro expansion, whitespace normalization and anchor/tag removal'
        if normalize(original_expression) != normalize(native_expression):
            assert old in {'eq-chi-first', 'eq-chi-second', 'eq-kappa'}, (unit['native_label'], label, old)
            original_expression = original_expression.replace(r'\xrightarrow{\sim}', r'\longrightarrow')
            relation = 'context defines the canonical map with an ordinary arrow; source theorem later asserts it is an isomorphism'
        assert normalize(original_expression) == normalize(native_expression), (unit['native_label'], label, old)
        equations.append({'native_label': label, 'unit': unit['native_label'], 'source_label': old, 'relation': relation})
assert len(equations) == 250

guard = json.loads((ORIGINAL / (P + 'prior_accepted_188_guard.json')).read_text())
for name, expected in guard['units'].items():
    assert sha(ROOT / 'deliverables' / name) == expected, name
assert sha(ROOT / 'stacks_units/RECORDS.jsonl') == guard['RECORDS_sha256']
assert sha(ROOT / 'VOL_III_D_SCHEMES_STACKS_HOMES.tsv') == guard['STACKS_HOMES_sha256']

by_label = {u['native_label']: u for u in mapping}
old_harness = ORIGINAL / 'verification/verify_paper19_native_units.tex'
head = old_harness.read_text().split('\\input{', 1)[0]
inputs = ''.join('\\input{' + by_label[label]['effective_staged_path'] + '}\n' for label in order)
harness = OUT / 'verification/verify_paper19_native_successor.tex'
harness.parent.mkdir(exist_ok=True)
harness.write_text(head + inputs + '\\end{document}\n')
scratch = ROOT / 'work/paper19_blind/native_successor_build'
scratch.mkdir(parents=True, exist_ok=True)
shutil.copyfile(harness, scratch / harness.name)
result = {
    'status': 'equation-expression transport and immutable-input checks passed; mathematical readings separate',
    'effective_units': 22, 'equation_anchors_compared': len(equations),
    'all_equation_expressions_matched_V3': True,
    'explicit_map_definition_arrow_cases': sum('ordinary arrow' in r['relation'] for r in equations),
    'source_V3_sha256': sha(source_path),
    'checker_sha256': sha(Path(__file__)),
    'old_generator_read_without_execution_sha256': sha(original_generator),
    'pre_existing_188_and_central_tables_unchanged': True,
    'authored_harness_sha256': sha(harness),
    'scratch_build_path': str(scratch),
    'equations': equations,
}
(OUT / (P + 'successor_verification.json')).write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({k: v for k, v in result.items() if k != 'equations'}, indent=2))
