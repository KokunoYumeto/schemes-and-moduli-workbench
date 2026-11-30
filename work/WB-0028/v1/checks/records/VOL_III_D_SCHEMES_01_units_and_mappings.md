# First paper: unit conversion, proof checks and exact mappings

Date: 29 November 2026. Recorder and unit checker: GPT-6 Astra (OpenAI),
ChatGPT Pro mode, worker `/root/inventory`. The runtime does not expose the
effort setting. The parent worker is the same model, as is `/root/sa23_audit`.
No human, different-family or formal-certificate check is asserted.

## What was read and checked

This worker completed a statement-only independent proof before opening the
earlier restoration proof or the current paper. That proof is preserved in
`independent_restoration.md`. After completing it, this worker read all eight
statements and all their proofs in the final first paper, then opened the
complete SA23 D1–D4 source block and the historical records. The subsequent
reading and unit conversion are targeted proof checks, not further blind
re-proofs. Each current event identifies which of these actually happened.

The primary writer reports a line-by-line check of the full final argument.
That report is recorded in `VOL_III_D_SCHEMES_01_page_review.md`; its visual
page check is separately identified and is not a mathematical certificate.
The independent SA23 worker's source and expert/newcomer readings are recorded
in `sa23_audit/VOL_III_D_SCHEMES_SA23_D1_D4_audit.md`. These records support the
current check events; inherited ledger checks retain their separate history.

The unit checker verified the following precise points.

| Unit | Check |
|---|---|
| Artinian affine compactness | Every Artinian module is given its discrete topology; the product is linearly compact; a finite-support linear map to a discrete module is continuous; its solvable affine equation is a closed coset. The finite-intersection property therefore applies for any set of variables. |
| Closed pro-Artinian quotient | Closedness gives the intersection of the ideals D+U. Prescribed residues and compatibility are affine equations in Artinian C-modules. A single dominating index solves each finite subsystem. The same coordinate kernels determine both topologies. |
| Square-zero lifting | The error between two lifts is a derivation because the quadratic term vanishes. Scalar and unit conditions are included. Compatibility is affine and each finite subsystem descends from one dominating quotient. The open square of the kernel of the residue map gives continuity of every chosen algebraic lift. |
| Closed-power tower | Reduction modulo each open ideal controls the closure of every power. This gives the square-zero successive kernels. Quotientwise nilpotence gives eventual residues and injectivity; closedness gives surjectivity; containment of a closed power in every open ideal gives the inverse topology comparison. |
| Full lifting theorem | Closed quotients remain pro-Artinian; successive closed kernels are square-zero; the quotient topology is unchanged by iterated quotienting. Countable induction supplies compatible continuous maps, and the closed-power comparison recovers the required continuous lift. A and B need no ideal basis. |
| Nonlinear lift set | In k[t]/(t cubed), evaluation at zero and at t are lifts. In characteristic different from two, their midpoint fails multiplicativity on x squared, since t squared/2 differs from t squared/4. |
| Deligne's polynomial example | An infinite field permits avoidance of any finite forbidden set. A simultaneous solution fails at its own value of x. |
| Historical correction | The non-affine lift locus and failure of polynomial compactness invalidate the printed proof method. They do not contradict the lifting theorem, whose original hypotheses are retained in the repaired proof. |

No fault was found in these checks. The algebraic compactness argument uses the
ordinary axiom of choice. It does not assert finite-set compactness for
polynomial equations.

## Exact source comparison

The complete original EGA statement and its defective proof were read in
`latex_sources/EGA_FR/source/ega4/ega0-19-fr.tex:1370–1447`, printed
pp. 85–86. The published withdrawal was read in
`latex_sources/EGA_FR/source/ega4/ega4-errata-addenda-list3-fr.tex:297–300`,
Err_IV 8, printed p. 347. Deligne's letter was read in
`his_text/23/23_scan060.tex`, particularly line 17. These are source references;
the original files are excluded from this return.

The SA23 statements were compared in full at
`returns/RESEARCH_SA23/RESEARCH_SA23/sections/algebra_D.tex:14–171`.
There are exactly five freshly supported same-result links:

| Earlier identity | Current label | Exact identification |
|---|---|---|
| E:RESEARCH_SA23:SA23-D-1 | lemma-artinian-affine-compactness | All module variables, equation targets, arbitrary index sets, finite support and finite solvability agree. |
| E:RESEARCH_SA23:SA23-D-2 | lemma-closed-proartinian-quotient | All open ideals, the closed ideal, the comparison map and both topologies agree. |
| E:RESEARCH_SA23:SA23-D-3 | theorem-proartinian-lifting | The arbitrary topological base and source, all target hypotheses, open squares and continuous lifting conclusion agree. |
| E:ega-0IV:19.3.12 | theorem-proartinian-lifting | The original three hypotheses and conclusion are retained. Nilpotence in each discrete quotient makes the original topological nilpotence explicit; no new generalization is claimed. |
| E:RESEARCH_SA23:SA23-D-4 | proposition-ega-proof-restored | The bad affine step, valid Deligne counterexample, historical withdrawal and true lifting conclusion are the same adjudication. |

The dossier claim `E:DOSSIER_EGA_SGA:C-SA23-ega-053` is Deligne's narrower
objection, and `E:DOSSIER_EGA_SGA:SA23-1303` is its historical editorial item.
The current proposition addresses them and supplies the repaired conclusion.
Neither is equated to the full theorem or to the entire conjunction in the
current proposition. Their inventory rows therefore have no `same_as` or
`merged_into` value. The same-leaf hard-Lefschetz request is excluded from this
comparison.

## Classical compactness and Stacks

The author TeX of George M. Bergman's *Continuity of homomorphisms on
pro-nilpotent algebras* was opened at
<https://math.berkeley.edu/~gbergman/papers/pro-np2.tex>.
Definition 1 is at lines 151–164 and Lemma 3(i),(iv), including its proof, at
lines 198–249; the printed locations are pp. 750–752. The file's SHA-256 is
`c9448364749da8306d4596fef1194ad4a81855c8feb8ce648a786eadcab12a8c`.
The reference's volume year is 2011; publication occurred in 2013.

The paper's affine-equation result is a short specialized deduction from
these clauses and the definition, not a verbatim identical lemma. Its Stacks
home therefore records `special_case_of` with an outside target and retains
a unit containing the complete closed-coset deduction. The citation credits
classical linear compactness and makes no priority claim.

Attached Stacks Tag 07EB, `more-algebra-definition-formally-smooth`, was read
at `stacks/source/more-algebra.tex:9139–9153`. It gives the square-zero lifting
definition for linearly topologized rings. The paper explicitly gives the
EGA definition and permits arbitrary topologies on A and B, so the unit does
not silently substitute the more restrictive convention.

Tag 07NJ, `more-algebra-lemma-lift-continuous`, and its complete proof were
read at `stacks/source/more-algebra.tex:9256–9321`. It has adic source and
target hypotheses but permits non-Artinian discrete target quotients. The
current theorem permits an arbitrary directed Artinian-quotient topology.
Neither full set of hypotheses implies the other. Their common-range
conclusion is the same continuous lift; the comparison relation is `none`,
not `same` or `generalizes`. The five target fields are empty for that relation.

The previous D1 placement mentioned Tags 0597 and 059W. Their full statements
and proofs were reopened in `stacks/source/algebra.tex:20747–20767` and
`22052–22094`. They concern countable Mittag-Leffler systems and countably
generated Mittag-Leffler modules respectively. They do not supply the full
arbitrary-index affine-equation statement. None of these readings found an
error in the Stacks text; `STACKS_ERRATA.tsv` consequently has its required
header and no invented error row.

## Unit conversion and reproduction

Each unit is original text derived from this run's own paper. Implicit
hypotheses referring to “Theorem A” have been expanded in the closed-quotient,
square-zero and closed-power statements. Formal smoothness is defined
explicitly in the main and square-zero units. The custom closure macro is
replaced by standard notation, local dependencies use unique unit labels,
and outside references use the unit bibliography. No attached Stacks or
outside proof has been copied. The dependency order is in
`checks/stacks_units/more-algebra/UNIT_ORDER.txt`.

The reproducible builder is
`checks/code/VOL_III_D_SCHEMES_first_paper_records.py`. It extracts statement and
proof line ranges from the final paper, creates the units, and upserts only
its owned rows in the central tables. It preserves unrelated entries.
Running it twice is idempotent. The mathematical judgments and identity
maps are explicit authored data; the parser makes no mathematical inference.

The assembled unit build passed with pdfTeX 3.141592653-2.6-1.40.26 on
29 November 2026: zero overfull boxes and no unresolved references or
citations. This is a syntax and cross-reference check, not a second visual
review of the already reviewed seven-page paper. The working harness and
its PDF remain outside the deliverable tree. The small build result is
`VOL_III_D_SCHEMES_01_units_build.json` in this records directory.

Reproduction from the task workspace:

```bash
python checks/code/VOL_III_D_SCHEMES_first_paper_records.py
python checks/code/VOL_III_D_SCHEMES_build.py work/unit_checks/more-algebra/verify_units.tex
```

The source ledger inventory remains 7,345 identities. The first paper adds
eight current printed entry identities and one cited classical dependency,
so the root inventory has 7,354 rows after this overlay unless another paper
has already added its own entries. These counts measure different things;
none of the additions changes the verified source-manifest total of 8,088.
