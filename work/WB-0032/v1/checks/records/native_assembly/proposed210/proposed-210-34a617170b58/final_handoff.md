# Proposed 210-unit native integration handoff

Sealed 2026-11-30T08:32:04.580520+00:00. Current worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by runtime; 29–30 November2026.

## Result and precise status

The actual registered-copy upstream Makefile target for the single volume
extension passed on 188 accepted units plus 22 immutable staged Paper XIX units.
The final PDF has **180 pages**. It has no undefined references or citations,
overfull boxes, multiply-defined labels, or duplicate PDF destinations in the
final TeX log. This is proposed integration verification. It does not accept or
centrally publish the 22 additions and creates no mathematical proof event.

The final `build.json` is stable, SHA256 `86f525ac13d3bb1f4560ca26f1597b8c400a9566c9b2a314c7e67d7848384982`.
The final scratch PDF SHA256 is `baed60daac0883cac280a0e9fde63685dc5aaa8378ee458fa6746f90f82ef5de`.
The extension source SHA256 is `d97269fe6391734d9a993c9be848f408d27545a8fdabccfdd5c1f8b6fbf6013f`.

## Actual builds and preserved history

The initial fresh serial Make run finished 2026-11-30T08:22:39.999864+00:00, exit0.
It executed all118 auxiliary targets. Its 180-page PDF was compiler-clean.
Visual inspection of initial page1 identified two missing word spaces in the
authored wrapper introduction. The initial build metadata, exact wrapper/helper
bytes and scratch PDF are preserved in `initial_clean_trial`; this was a
successful build with a bounded prose-layout correction, not a failed Make run.

The final run finished 2026-11-30T08:28:02.297714+00:00, exit0. It re-executed **2**
auxiliary targets; all118 prerequisites were complete. The independent verifier
confirms that the only chapter/helper delta between those trials is exactly
the two spaces in “assembles 188 ... and 22”. No mathematical unit changed.
Both full logs and diagnostic files remain in scratch with hashes in the build
records. There were zero failed actual Make attempts in this proposed210 task.
Earlier188 font-map and layout failures remain preserved in their old records.

## Input and byte integrity

The independent byte verifier imports no assembler code. It extracts each of
the210 unit intervals from the produced chapter using exact offsets, compares
them byte for byte with their input files, and records every result in
`embedded_unit_verification.tsv`. All188 accepted and all22 staged units pass.
All337 input guards, all240 assembly-input hashes and all154 original pinned
source files pass. The old188 helper and36 old188 assembly artifacts remain
unchanged. The original53-file XIX stage and30-file sparse successor remain
hash-identical and mode0444. The effective22 units use12 successor overrides
and10 original paths. The central188 RECORDS snapshot remains unchanged.

The helper enforces the old188 whole-unit equation prefix separately from the
actual per-unit XIX equation-anchor lists. All210 primary labels and425
secondary equation anchors are unique. The173 nonself proof-environment
reference constraints admit an order. They are conservative ordering
constraints, **not** a certified logical proof DAG. One previously disclosed
Cohen-theorem self-pointer is contextual and supplies no ordering edge.

## Chapter placement, notation and bibliography

The original14 native homes remain in the input records. One extension chapter
is registered immediately after `stacks-introduction`, as accepted in principle
by the parent. Only the isolated upstream copy changes `Makefile`,
`preamble.tex` and `chapters.tex`; attached sources are untouched.

The authored wrapper uses scoped notation, `amssymb` and `mathrsfs`, a centered
392pt body, numeric `amsplain` bibliography labels and extension-local unique
hyperlink destinations. It supplies no corollary compatibility environment.
No arbitrary permanent Stacks tag is minted. The single-chapter order retains
the native references and all immutable mathematical text.

The58 actually cited home/key pairs are namespaced without changing their
historical bibliography fields. The staged XIX bibliography is separately
hash-guarded, but the22 staged files contain no TeX citation commands. Therefore
they introduce no new rendered bibliography entry in this wrapper. Their
credit/provenance remains in the proposed input metadata and the exporter
records. The unchanged bibliography content is not a new literature check.

## Bounded PDF review

The worker visually inspected final pages **1,133,151,155,167,175,180** at110dpi.
Those pages show readable equations and text, intact margins and resolved
reference numbers. Exactly173 final pages were not visually inspected. The
separate `visual_review.json` lists each viewed page and its PNG hash. The
actual-build record deliberately continues to make no page-inspection claim.
No whole180-page visual review or mathematical rereading is asserted.

## Reproduction and reviewable evidence

From the workspace root, while the frozen188 central input guards still match:

```sh
python checks/code/VOL_III_D_SCHEMES_native_assembly_proposed210.py assemble
python checks/code/VOL_III_D_SCHEMES_native_assembly_proposed210.py build --snapshot proposed-210-34a617170b58 --jobs 1
python checks/code/VOL_III_D_SCHEMES_native_assembly_proposed210.py collect --snapshot proposed-210-34a617170b58
python checks/code/VOL_III_D_SCHEMES_verify_proposed210.py
```

The preparation helper creates the proposed input metadata from guarded
accepted188 and sealed successor inputs. It performs no central mutation.
After a later central210 commit, the original188 central guard is expected to
fail; reproduce in an isolated frozen input workspace, never silently rebase
these historical guards. The sealing helper records the actual manual page
observations and must not be treated as an automated visual reviewer.

The authoritative package consists of `assembly.json`, `build.json`,
`registration.json`, `unit_order.json`, `embedded_unit_verification.tsv`,
`final_integrity.json`, `visual_review.json`, `integration_events.tsv` and
`completion_receipt.json`. All raw source copies, build logs and PDFs remain
outside deliverables in scratch. Root acceptance and the separate guarded
central Paper XIX transaction remain the next actions.
