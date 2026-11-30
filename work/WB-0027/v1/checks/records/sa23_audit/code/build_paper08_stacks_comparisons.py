#!/usr/bin/env python3
"""Actual full source readings and exact Paper VIII Stacks comparisons."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'records/sa23_audit'
units = {r['tag']: r for r in csv.DictReader((ROOT / 'source/stacks/STACKS_UNITS.tsv').open(), delimiter='\t')}
actor = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime; worker /root/sa23_audit'
data = [
 ('00HT', 'The full seven-part localization criterion supplies the equivalence of flatness over A versus A_p for B_q and the generalization stability of the flat locus for arbitrary ring maps. It does not imply openness. The source gives the proof of(6),(7) and explicitly omits straightforward deductions of the other clauses; those omissions are not represented as an independent full reproof.'),
 ('00RC', 'For an arbitrary base ring, a finitely presented algebra and a finitely presented module have open target flat locus. Taking M=B gives the first positive repair. Finite presentation is essential to this application and is not supplied by Noetherianity of the source and target alone. The whole lemma is stronger than the M=B assertion, but does not include the separate geometrically regular-fibre repair. Root already recorded the proof’s global-dimension wording typo; no duplicate erratum is added here.'),
 ('00TF', 'The pointwise criterion assumes finite presentation near q, flatness of the local ring at q over the base localization and smoothness of the fibre at q; it concludes smoothness at q. These are exactly the positive repair’s local hypotheses. The lemma is not a general arbitrary-Noetherian-map openness theorem.'),
 ('0321', 'Every characteristic-zero field extension is formally smooth; in positive characteristic this is equivalent to separability. The generic fraction field is the purely transcendental extension k(z_i), so its discrete formal smoothness follows. The source’s displayed proof invokes two earlier field-extension results; this source reading is not labeled a fresh proof without dependencies.'),
 ('033E', 'Faithfully flat descent of Noetherianity applies after the norm lemma identifies R_k tensor_k K with R_K for an algebraic closure K. It does not itself identify those two localizations; that identification is the separate scalar-descent proof. The two hypotheses faithful flatness and Noetherian target are both retained.'),
 ('0381', 'The equivalence between regularity after all finitely generated field extensions and after all finite purely inseparable extensions supplies the meaning of geometric regularity for a Noetherian k-algebra. For the field-base generalization proof, finite field extension commutes with localization and regularity localizes. The complete lemma and displayed proof were read.'),
 ('0382', 'Definition of geometric regularity for a Noetherian algebra over a field, with the full equivalent conditions of0381 expanded below. This is a definition, not an openness or smoothness theorem. It is valid without finite type over the field.'),
 ('038T', 'The scheme definition quantifies over finitely generated field extensions and all points above the given point. It requires a locally Noetherian scheme over the field, not finite type. It is included to make the comparison with local fibre rings exact.'),
 ('038U', 'For a locally Noetherian scheme over a field, geometric regularity at a point is equivalent to geometric regularity of its local ring and to the stated finite purely inseparable base-change test. This bridges the fibre-point and local-fibre-ring formulations without assuming the total base ring Noetherian. It is not an openness theorem.'),
 ('038X', 'For schemes locally of finite type over a field, geometric regularity at a point is equivalent to smoothness there. This is exactly the fibre input in the finite-presentation repair. The finite-type hypothesis may not be omitted or inferred for the cusp counterexample.'),
 ('0399', 'The scheme version concerns a locally finitely presented morphism and a locally finitely presented quasi-coherent module. Its affine application to the structure sheaf agrees with00RC. This is the full content of the existing reference identity D11_Stacks0399; it is a proper clause/input of the combined positive repair, not whole-identical to it.'),
 ('07EL', 'The full theorem treats every Noetherian local algebra over a field with its maximal-ideal topology: in characteristic zero formal smoothness is equivalent to regularity, and in positive characteristic to geometric regularity and the other displayed conditions. It is the direct field-base criterion for the historical A11 proof and the localization proposition. It does not identify discrete formal smoothness with the adic notion and does not assert openness. Root already recorded the omitted target J in xi double-prime; no duplicate erratum is added.'),
 ('07NQ', 'The full Noetherian local-map criterion equates maximal-adic formal smoothness with flatness and geometric regularity of the closed fibre. Specializing the base to a field makes it a valid indirect source for A11. Replacing it with the direct07EL theorem refines the locator, not repairs an invalid theorem or a false implication. It does not assert that all fibres are regular over arbitrary non-G-ring bases.'),
 ('0AFS', 'For a Noetherian local ring, regularity is equivalent to finite global dimension, and every prime localization is regular. The localization consequence is the needed field-base generization input. No openness conclusion is contained in this theorem.'),
 ('0EC0', 'Kunz’s criterion says a Noetherian positive-characteristic ring is regular exactly when Frobenius is flat. Its localized form independently identifies the Frobenius flat locus with the regular locus. It is a known alternative proof/credit source; the paper’s explicit cusp relation avoids needing a new proof of the general Kunz theorem. Reading the Stacks proof is not represented as opening Kunz’s original1969 paper.'),
]
rows = []
for tag, comparison in data:
    r = units[tag]
    path = ROOT / 'source/stacks/source' / f"{r['chapter']}.tex"
    text = path.read_text()
    label = r['label'].removeprefix(r['chapter']+'-')
    pos = text.index('\\label{'+label+'}')
    start = text.rfind('\\begin{', 0, pos)
    is_definition = tag in {'0382','038T'}
    terminator = '\\end{definition}' if is_definition else '\\end{proof}'
    end = text.index(terminator, pos)+len(terminator)
    first, last = text.count('\n',0,start)+1, text.count('\n',0,end)+1
    statement = r['statement']
    if tag == '0382':
        statement += ' Expanded condition0381: a Noetherian k-algebra A is regular after every finitely generated field extension k prime/k; equivalently after every finite purely inseparable extension.'
    read_scope = 'Complete attached definition read; no proof is associated with this definition.' if is_definition else 'Complete attached statement and displayed proof read in this run; referenced results and explicitly omitted details remain dependencies, not a claimed fresh independent reproof.'
    rows.append(dict(tag=tag, origin=r['origin'], label=r['label'], source_file=str(path.relative_to(ROOT)),
        source_lines=f'{first}-{last}', full_source_statement=statement, comparison=comparison,
        read_scope=read_scope, checker=actor, date='2026-11-29'))
with (OUT / 'VOL_III_D_SCHEMES_paper08_Stacks_comparisons.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)

sections = [
 dict(tag='07EK', exact_unit='07EL', disposition='Valid section tag refined to the direct field-local theorem; not an error', official_url='https://stacks.math.columbia.edu/tag/07EK', official_open_ref='turn970147172view0', checker=actor, date='2026-11-29'),
 dict(tag='00R8', exact_unit='00RC', disposition='Valid section tag refined to the exact flat-locus theorem; not an error', official_url='https://stacks.math.columbia.edu/tag/00R8', official_open_ref='turn970147172view1', checker=actor, date='2026-11-29'),
]
with (OUT / 'VOL_III_D_SCHEMES_paper08_section_locators.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(sections[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(sections)
print(f'Wrote {len(rows)} full unit comparisons and2 section-locator refinements; no central tables or errata changed.')
