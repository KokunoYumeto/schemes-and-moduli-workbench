# Accepted 188-unit extension: final assembly handoff

## Result and exact scope

The original single-volume extension built successfully with the actual pinned
Stacks Makefile in an isolated source copy. The final chapter has **137 pages**.
The compiler reports no undefined references or citations, no overfull boxes,
no multiply defined LaTeX labels, and no duplicate PDF destinations. All 118
required auxiliary targets are present; the first successful 188-unit trial
executed all 118, and the final incremental trial executed the two changed
chapter/index targets. This is a chapter build, not a full book, website, tagged
edition, publication, or mathematical proof check. Earlier per-paper harnesses
retain their separately limited meaning.

Final trial: 30 November 2026, 07:03:56.085881–07:04:02.950772 UTC.
Pinned source: `a04446e`; engine: pdfTeX 1.40.26, TeX Live 2025/dev/Debian.
The exact command, source registration, log path/hash and diagnostics are in
`build.json` and `registration.json`. The PDF and all raw logs remain in scratch.
The `build.json` visual-review field describes the build-time state; the later
`visual_review.json` supplies the precisely scoped completed page review.

## Integrity and layout

The final validation checks **215 accepted input hashes**, **188 exact embedded
native byte ranges**, and **154 pinned upstream input hashes**. All pass.
The current RECORDS hash is
`a2076c43d31ed58e5a450cb838ff4e4994765163c132ce012f9abc4002fe9d10`.
The assembled chapter hash is
`5ade3a99ad8cc35f4fd5bafb51bf9d150e1995618c5a7d9d25700abd0f422c46`.
The final PDF hash is
`bb86b5f4e45971ed1bd27c2a3f63eded858f3789506803d264cb910eec68db77`.

All fixes are in the authored wrapper. The centered text width is 392 TeX points,
32 points wider than the pinned 30pc body, with side margins reduced by 16 points
each. It remains comfortably within the letter page. The wrapper uses numeric
`amsplain` bibliography labels, local `mathrsfs` support, two-em emergency stretch,
and `hypertexnames=false` to give explicitly numbered equations unique PDF
anchors. The accepted visible equation numbers and mathematical text are
unchanged. Paper XVIII macros are scoped to each of its own 29 units. No
corollary compatibility environment remains: root's independently accepted
nine-unit normalization already closed that separate native-format gate.

The reviewer actually inspected pages **1, 8, 28, 29, 52, 53, 54, 55, 61, 62,
79, 80, 91, 99, 136 and 137**, all at the final PDF hash. This covers the prior
long-display and citation overflow locations, the Koszul bullet exposed by
reflow, representative local notation/equation anchors, title and bibliography.
No clipped text, missing glyphs, collisions or margin overflow was observed on
those pages. **The other 121 pages were not visually reviewed.** The compiler
checks apply to the whole chapter; visual acceptance is limited to those 16
pages. This is not a new mathematical reading or proof event.

## Reference and bibliography constraints

The chapter contains 188 primary labels, 175 subordinate equation anchors and
72 local-equation-reference occurrences. Its conservative native reference
ordering has 146 proof-environment occurrences and 128 distinct non-self pairs;
it is acyclic. This is a syntactic ordering check, not certification of a
logical proof DAG. Home annotations preserve the 15 original source homes.
The sole contextual self-pointer in `theorem-noetherian-adic-cohen-lifting`
identifies automorphisms with that same theorem's conclusion and is not a
premise. Its deviation from the strict upstream no-self-reference style remains
explicit; no mathematical cycle is alleged. The sole qualified native alias is
recorded in `assembly.json` and introduces no mathematical statement.

The 58 home/key bibliography pairs retain every accepted entry field and all
historical access annotations. Only keys are namespaced; numeric AMS labels
avoid the observed protected-accent failure. Repeated published works therefore
remain visibly separate where their accepted historical entries differ. This
is deliberate provenance preservation, not fresh bibliography access or merging.

## Retained trials and limitations

`trial01_success_with_layout_gates/` preserves the first successful 188-unit
assembly: 146 pages, six overfull boxes above two points and eleven duplicate
PDF destinations. Its diagnostic addendum explicitly records those destinations;
the initial label-warning check alone had missed them.
`trial02_success_with_one_layout_gate/` preserves the intermediate 141-page
assembly with destinations fixed and one Koszul-line overflow. The final
137-page trial fixes that last overflow by the approved wrapper width change.
Neither earlier successful PDF received a visual-review claim.

`../preliminary_trial_history.json` preserves the three failed 159-unit trials,
including the scratch-only Xy-pic font-map setup, parallel auxiliary-file race
and malformed `amsalpha` label. The first trial's complete raw log was lost
before per-attempt retention was introduced; that limitation remains explicit.
The subsequent raw logs and diagnostic artifacts are retained in scratch.

The native chapter, bibliography, source hash maps, reference audit and build
helper are original deliverables. Upstream source copies, extracted attached
source passages, rendered PDFs/images and raw trial logs are not shipped here.
No source carrier, accepted native unit, paper, central ledger table, permanent
tag, proof-status record or workbench version was changed by this assembly work.

## Reproduction

Run from the workspace root:

```bash
python checks/code/VOL_III_D_SCHEMES_native_assembly.py assemble
python checks/code/VOL_III_D_SCHEMES_native_assembly.py build --snapshot accepted-188-a2076c43d31e --jobs 1
python checks/code/VOL_III_D_SCHEMES_native_assembly.py collect --snapshot accepted-188-a2076c43d31e
```

`assemble` freezes the currently accepted record set; if it has changed, use the
new snapshot identifier reported by that command. Build products stay in scratch.
A new build does not inherit this manual visual review; compare its PDF hash and
record any new review separately. `completion_receipt.json` hashes the current
fixed handoff, helper and assembly artifacts. Historical trial directories are
preserved independently.

Current worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed
by runtime; 29–30 November2026.
