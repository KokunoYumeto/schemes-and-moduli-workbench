#!/usr/bin/env python3
"""Record the actual complete Stacks readings and bounded Paper VI comparisons."""
import csv
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
OUT=ROOT/'records/sa23_audit'
units={r['tag']:r for r in csv.DictReader((ROOT/'source/stacks/STACKS_UNITS.tsv').open(),delimiter='\t')}
actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime; worker /root/sa23_audit'
data=[
 ('00TI','The exact discrete square-zero lifting definition used throughout P6. The algebra-retract lemma and lift-adjustment lemma are short deductions from this definition, not full statements contained in the definition. Tag00TH is the valid broader section locator; refining it to00TI/031J is not correction of an invalid or obsolete tag.'),
 ('031H','Composition of formally smooth maps is the known sufficiency input in the Tanimoto deduction. It says nothing by itself about the infinite coefficient space or finite absolute p-degree. The attached proof is explicitly omitted with a diagram hint; this record does not invent a fuller Stacks proof.'),
 ('031J','Condition1 implies condition6 gives projectivity of ordinary differentials. This is the first proper clause of old SA23-A-01, not its algebra-retract clause and not the whole two-clause lemma. The old special_case_of placement is therefore too broad as a whole-statement relation. In the proof, the source tensor subscript R at line38020 should be P; current local and official sources were both opened, and a separate STACKS_ERRATA row preserves that exact finding.'),
 ('031K','The split differential sequence allows extension of a derivation across a separable field extension in the characteristic-zero proof. Its hypothesis that B to C is formally smooth is not the conclusion of the new lift-adjustment lemma; it is not a theorem equating a split coefficient map with relative smoothness without additional hypotheses. No whole P6 unit is equated with this source.'),
 ('0321','Known field-extension formal smoothness iff separability, with all characteristic-zero extensions allowed. This supplies the retract consequences and the zero-variable boundary. The boundary proposition additionally records freeness of every field differential space; the full printed proposition is not declared identical to this narrower source statement. Tag031U is the valid broader section locator, refined here to the exact field units, not an obsolete source tag.'),
 ('0322','Known field-extension criteria, particularly separability iff injection of K tensor Omega(k/F_p) into Omega(K/F_p). Together with07P2 this ensures a base p-basis stays independent and extends to a finite absolute basis when K has finite absolute degree. Neither this field theorem nor its differential injection classifies discrete smoothness of a power-series ring.'),
 ('07P2','Complete field p-basis/differential-basis equivalence and extension of p-independent families. Used for the field kernel formula ker(d)=kF^p and the field-basis part of Theorem B. The source only concerns fields: the formal-series algebra expansion and EGA21.2.5/21.2.7 application remain separate. The proof has z^p-x where it should have z^p-x^p at line11408; local and current official sources were opened and the exact typo is recorded separately.'),
 ('05CF','A projective module is a direct summand of a free module. The separation lemma additionally uses t-adic separation of the ring and proves a new conclusion by a coordinate argument. It is a deduction from this result, not a literal special case of the displayed equivalence. Correct the old A02 whole-statement special_case_of relation to none, while retaining the exact dependency and its short proof.'),
]
rows=[]
for tag,note in data:
 r=units[tag];path=ROOT/'source/stacks/source'/f"{r['chapter']}.tex";text=path.read_text();label=r['label'].removeprefix(r['chapter']+'-')
 pos=text.index('\\label{'+label+'}');start=text.rfind('\\begin{',0,pos)
 if tag=='00TI':end=text.index('\\end{definition}',pos)+len('\\end{definition}')
 else:end=text.index('\\end{proof}',pos)+len('\\end{proof}')
 first=text.count('\n',0,start)+1;last=text.count('\n',0,end)+1
 scope='Complete attached definition read.' if tag=='00TI' else 'Complete attached statement and proof text read in this run; a proof explicitly omitted by the source remains omitted.' if tag=='031H' else 'Complete attached statement and proof read in this run.'
 rows.append(dict(tag=tag,origin=r['origin'],label=r['label'],source_file=str(path.relative_to(ROOT)),source_lines=f'{first}-{last}',full_source_statement=r['statement'],comparison=note,read_scope=scope,checker=actor,date='2026-11-29'))
with (OUT/'VOL_III_D_SCHEMES_paper06_Stacks_comparisons.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print(f'Wrote {len(rows)} complete source-scope comparisons; no central placement changes.')
