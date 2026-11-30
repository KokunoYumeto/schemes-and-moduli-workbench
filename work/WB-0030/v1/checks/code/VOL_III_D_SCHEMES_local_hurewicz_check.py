#!/usr/bin/env python3
"""Exact integral chain calculations for the finite local-Hurewicz example.

Original focused implementation, 29 November 2026, CC0-1.0.
The finite facet list is the mathematical input from the attached SA22
construction. This program builds all chain matrices afresh, verifies d^2=0,
and computes integral Smith invariants. It certifies those finite calculations,
not van Kampen, Hurewicz, or sheaf-cohomology comparison.
"""
from itertools import combinations
from pathlib import Path
import argparse, hashlib, json, platform
import sympy as s
from sympy.matrices.normalforms import smith_normal_form

FACETS = [(1,2,3),(1,2,4),(1,3,5),(1,4,6),(1,5,6),
          (2,3,6),(2,4,5),(2,5,6),(3,4,5),(3,4,6)]

def chain_data(facets):
    dimension = max(map(len,facets))-1
    simplices = {q: sorted({f for top in facets for f in combinations(top,q+1)})
                 for q in range(dimension+1)}
    boundary = {}
    for q in range(1,dimension+1):
        rows={f:i for i,f in enumerate(simplices[q-1])}
        d=s.zeros(len(rows),len(simplices[q]))
        for j,face in enumerate(simplices[q]):
            for i in range(q+1):
                d[rows[face[:i]+face[i+1:]],j]=(-1)**i
        boundary[q]=d
    for q in range(2,dimension+1):
        assert boundary[q-1]*boundary[q] == s.zeros(len(simplices[q-2]),len(simplices[q]))
    homology={}
    smith={}
    for q in range(dimension+1):
        incoming=boundary.get(q+1,s.zeros(len(simplices[q]),0))
        outgoing=boundary.get(q,s.zeros(0,len(simplices[q])))
        diagonal=smith_normal_form(incoming,domain=s.ZZ)
        vals=[abs(int(diagonal[i,i])) for i in range(min(diagonal.shape)) if diagonal[i,i]]
        smith[q+1]=vals
        homology[q]={'free_rank':len(simplices[q])-outgoing.rank()-incoming.rank()-(q==0),
                     'torsion_invariants':[v for v in vals if v>1]}
    return simplices,boundary,homology,smith

def serialize_matrix(a): return [[int(x) for x in row] for row in a.tolist()]

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);args=p.parse_args()
    faces,d,h,smith=chain_data(FACETS)
    assert len(faces[0])==6 and len(faces[1])==15 and len(faces[2])==10
    assert h=={0:{'free_rank':0,'torsion_invariants':[]},
               1:{'free_rank':0,'torsion_invariants':[2]},
               2:{'free_rank':0,'torsion_invariants':[]}}
    chords=[e for e in faces[1] if e[0]!=1]
    cycle=d[2][[faces[1].index(e) for e in chords],:]
    assert cycle.det()==-2
    diagonal=smith_normal_form(cycle,domain=s.ZZ)
    assert [abs(int(diagonal[i,i])) for i in range(10)]==[1]*9+[2]
    susp=[tuple(sorted(f+(v,))) for f in FACETS for v in (7,8)]
    sf,sd,sh,ss=chain_data(susp)
    assert sh=={q:{'free_rank':0,'torsion_invariants':[2] if q==2 else []} for q in range(4)}
    cone=[tuple(sorted(f+(9,))) for f in susp]
    cf,cd,ch,cs=chain_data(cone)
    assert all(v=={'free_rank':0,'torsion_invariants':[]} for v in ch.values())
    out={'status':'PASS','date':'2026-11-29','python':platform.python_version(),'sympy':s.__version__,
      'scope':'Exact finite integral chains and Smith invariants only; topological and sheaf identifications are proved in the paper.',
      'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'base_facets':FACETS,'base_simplices':faces,'base_boundaries':{q:serialize_matrix(a) for q,a in d.items()},
      'spanning_tree':[(1,i) for i in range(2,7)],'chords':chords,
      'boundary_in_cycle_coordinates':serialize_matrix(cycle),'cycle_determinant':int(cycle.det()),
      'cycle_smith_diagonal':[int(diagonal[i,i]) for i in range(10)],
      'base_reduced_homology':h,'suspension_facets':susp,
      'suspension_simplex_counts':{q:len(v) for q,v in sf.items()},'suspension_reduced_homology':sh,
      'suspension_boundary_smith_invariants':ss,'cone_simplex_counts':{q:len(v) for q,v in cf.items()},
      'cone_reduced_homology':ch,'cone_boundary_smith_invariants':cs,
      'justification_for_torsion_computation':'C_q/im(d_{q+1}) maps onto the free group im(d_q), with kernel H_q. The sequence splits over Z, so its torsion invariants are exactly those of H_q.'}
    Path(args.output).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:out[k] for k in ['status','program_sha256','cycle_determinant','cycle_smith_diagonal','base_reduced_homology','suspension_reduced_homology','cone_reduced_homology']}))
if __name__=='__main__':main()
