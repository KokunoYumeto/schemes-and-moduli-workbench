# Paper XVIII: new exact finite certificate

This program was authored in the current session from the Q27b/Q39 mathematical constructions. It is **not** one of the absent original-return programs. It is source-aware computational corroboration by GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort unavailable. No blind-worker file was opened. The source-audit seal is unchanged.

## Actual runs

The successful generator run began at **2026-11-30 05:06:44 UTC**, using Python3.12.14 and only the standard library. Its log, full JSON certificate, and receipt use `certificate_run02` in their names. The certificate SHA256 is `803b9614a42d3d243a2878efe13894504fac78b7a091d19d4e3eeaa38efc5099`; final generator SHA256 is `79a6d1e0596fd4ea6fd7d640fd8606c0af96567c553067e1660b3001dea04e17`.

A first development attempt at05:06:12 UTC failed before producing a certificate. The test harness mistakenly requested the face–face identity for input dimension1, which would require an augmentation in degree−1. The nonaugmented identity is only tested from dimension2 onward in the corrected program. The failed code snapshot, full stdout/stderr log and receipt are retained. An unused future timestamp was mistakenly supplied to that failed invocation; no output certificate was created, and the external receipt gives the actual clock time. This implementation error was not a defect in the mathematical construction.

A separately authored verifier ran successfully at **05:08:25 UTC**. It reads the saved JSON and does not import the generator. It uses Fraction Gaussian elimination for determinants and graph reachability for closures, whereas the generator uses Bareiss determinants and bitset Warshall closure. The saved verification receipt records10 Smith certificates,3 integral chain complexes,7 preorder levels and2243 closure-relation pairs. This is a distinct algorithmic check by the same model, not an independent blind mathematician or a formal proof assistant.

## Exact mathematical contents

| Part | Verified finite result | Scope |
|---|---|---|
| First-total matrices | Actual homology is free rank1 in homological degrees1 and2; naive bar has only degree1; the specified comparison cycle maps with coefficient+1 | Integral matrix calculation; the identification with the ringed-topos projective resolution is supplied by the source proof |
| Two-triangle face-poset | Complete normalized chain ranks(8,18,12), boundary ranks(7,11), H0=H2=Z and H1=0 | Exhaustive finite integral certificate, including torsion absence |
| Top generator and cellular comparison | The displayed source cycle is primitive; the explicit subdivision sends the cellular generator to its negative | Complete basis/chain-map calculation, preserving sign conventions |
| Star simplicial quotient |14699 identities on input degrees0–6; nonbasepoint counts0,0,4,13,28,50,80; all175 target-atom d0 fibres in degrees2–6 | Bounded simplicial corroboration; intermediate degrees in identity tests extend to8 |
| Restricted-BC cell construction |19575 simplicial identities on input degrees0–6;18907 relation-monotonicity checks;2020 naturality checks for ell;232 terminal-object relations | Preorders are generated independently in degrees0–6; output/intermediate identity degrees extend to8 |
| First BC terminals | Correct terminal witnesses for n=1,2,3,4,5 | Exact finite categorical witnesses at these levels, not an all-degree proof |
| Restricted BC commas | All113 comma categories over targets of degrees0–5 are nonempty and connected | Establishes the finite categorical criterion for constant coefficients at those targets; all-degree argument remains the source proof |
| Full BC obstruction | Seven comma objects; the nonzero coefficient support has components{1aa,1a1,x[0012]} and{y[0123]}; colimit Z² maps to Z by(1,1), with primitive kernel(1,−1) | Exhaustive finite presentation over Z, including Smith reduction of its relation matrix |

Every integer boundary matrix and chain basis is included in the certificate. For each Smith reduction the certificate records elementary row/column operations and matrices U,V with `U A V=D`; the generator and separate verifier both check the identity and determinant±1. H1 is computed by expressing d2 in an integral basis of ker(d1) and reducing that relation matrix. It is not inferred merely from rational ranks. The top cycle is expressed in the unimodular kernel basis and has coordinate±1, certifying primitivity.

The preorder output contains every object, every generating relation and the complete transitive closure at each degree. The separate verifier reconstructs each closure by graph reachability. No numerical tolerance, floating-point rank, random test or downloaded algebra package enters either program.

## Reproduction

Run from `[external-host-path]`, substituting a new output filename because the generator refuses to overwrite an existing certificate:

```bash
python checks/records/ega_audit/PAPER18/VOL_III_D_SCHEMES_PAPER18_verify_counterexamples.py --output /tmp/paper18_new_certificate.json --run-utc 'ACTUAL UTC RUN TIME'
python checks/records/ega_audit/PAPER18/VOL_III_D_SCHEMES_PAPER18_check_saved_certificate.py /tmp/paper18_new_certificate.json
```

The timestamp argument is provenance only; it does not enter any mathematical computation. The successful output in this record uses the actual clock-tool value. The full simplicial theorem, the essential-topos identifications, and the all-degree base-change assertions are proved mathematically in the sources and require their own paper proof review. Finite enumeration is not offered as their replacement.
