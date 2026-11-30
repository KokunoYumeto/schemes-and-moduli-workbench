# XIX native export staging: scope, changes, and actual checks

This is later source-aware export work by `/root/coinduction_blind`,
GPT-6 Astra (OpenAI), ChatGPT Pro mode; runtime developer identity
GPT-6 Astra Pro; effort not exposed. It is separate from the sealed
statement-only reconstruction and the sealed V1 source-aware audit.
Those seven earlier files have not been changed.

## Final source binding

- V1 manuscript, read for the earlier sealed audit:
  `0e332da7eca58b0c50930c7ab4cfc09e97c7b3300cd1624ee665afad6be8919b`.
- V2 manuscript, whose complete V1-to-V2 delta was read in this phase:
  `3ad078372e5918a2988a3c33921a293191fe31b6b2eba7bb50c45359ccd89def`.
- Final V3 manuscript used by the generator:
  `f69fa49d2171bd4457001b45a4821950c5a0cdd42b67a8cea4962afc59528471`.
- V2/V3 bibliography:
  `85662ccea791abdde3acee005087272b43106576abbd28b8d0067b66645aff93`.

Both complete deltas are preserved in this directory. V2 clarifies
Theorem A's hypothesis boundary, distinguishes the two resolutions in
source credit, names the second-adjoint source variable, specifies the
representable resolution's faces and augmentation, namespaces two
manuscript anchors, and includes the fully calculated [1]-category
sign witness. The added literature-context paragraph is not used as
a proof input by the exported units; this worker has not independently
checked its two new external publications.

V3 replaces an injective-replacement phrase in the generic bounded
essential-image lemma by a bounded roof. For arbitrary abelian
categories the source C can be replaced by a quasi-isomorphic bounded
complex C' to represent the lifted map by a chain map. The displayed
cone differential and positive connecting map remain correct.
This clarification is needed for the fully abstract standalone lemma.
The earlier V1 audit did not isolate that generic-category wording
issue; its theorem-D application and the sealed original use the
equivariant category, which has enough injectives. The original
theorem-D argument is therefore unaffected. No earlier sealed record
has been rewritten to conceal or retroactively incorporate V3.

## Standalone export construction

The generator produces exactly 22 units in `native/sites-cohomology/`.
It keeps the paper labels in the mapping and uses the accepted
equivariant-prefixed native labels. `corollary-Ext` becomes the native
lemma `lemma-equivariant-relative-Ext`. The example has a separate
statement and a complete proof containing both calculations. No tags
are minted and no native record is marked centrally accepted.

Each unit repeats its mathematical definitions and standing setup;
none depends on an omitted shared preamble for mathematical hypotheses.
Generic homological lemmas use their own abstract-category contexts.
Custom manuscript macros are expanded to standard LaTeX expressions.
All 258 equation anchors are namespaced by semantic owner, for a total
of 280 unique unit/equation labels. References to maps used merely to
state a comparison are supplied locally and do not introduce a false
dependency on a main theorem. Actual native proof dependencies form
an acyclic graph, recorded separately from contextual pointers and
prerequisite-equation references. Main B and C receive their respective
portions of the shared printed proof.

The generic essential-image unit retains V3's bounded roof, so it
does not assume enough injectives in an arbitrary abelian category.
The slice-action theorem states its consequences explicitly rather
than leaving its statement as the paper-only phrase that B–D apply.
The general derived-limit proof replaces a context-only reference to
the equivariant bar contraction formula by the identical direct
append-terminal cancellation argument. This prevents an artificial
proof dependency of the abstract cosimplicial lemma on an equivariant
specialization.

## Native-only repair identified during root review

An intermediate generator incorrectly prepended condition (I) to the
entire first-resolution proposition. Its bar-resolution clause does
not require (I); only the later Ext and derived-Hom assertions do.
Root identified this loss of scope before the export was sealed.
The final unit now assumes goodness and one-sidedness, explicitly
reserves (I) for the clauses requiring it, and retains the unconditional
resolution assertion. Its final complete statement and proof were
read by this worker after the repair. This was an export-context
error, not a fault in the manuscript or the sealed reconstruction.

## Formatting, source reads, and dependencies

The author read ITEM_FORMAT, STACKS_FORMAT, the pinned Stacks native
formatting rules, the XVIII exporter pattern, and the working TeX
wrapper's cache setup. The relevant attached Stacks statements and
complete displayed proofs were read for 015Z, 064B, 070J, 0949, 07KC,
03DI, and 03DJ, including the needed slice and derived-limit context.
Only actually printed native references are listed as proof inputs.
The native references use real chapter-qualified labels, not literal
minted tags. No Stacks statement or proof is copied into the units.

The final metadata incorporates the V3 unit scopes supplied by
`/root/sa23_audit`, with that file's hash recorded by the generator.
The mapping, proof text, reference classification, and generator are
authored staging outputs. No central RECORDS, homes table, or accepted
unit was written. The existing 188-unit cohort and its central tables
have a hash guard, checked again by the validator.

## Build history and interpretation of checks

The initial bare LaTeX invocation failed before reading the document
because the system could not find `pdflatex.fmt`. This is an environment
failure, retained separately. The working wrapper generated a task-local
format. Two intermediate export-generation syntax issues were then
corrected: expansion of a leading-R macro needed token separation,
and `underline Z` needed braces after expanding the Z macro. Their
logs are retained in `history/`. These are not failures of a source
mathematical argument.

The final local native harness is compiled using the repaired wrapper.
The build receipt records its actual outcome. All runtime caches,
format/map files, compiler auxiliaries, and the verification PDF are
in `work/paper19_blind/native_export_build/`, not in this deliverable
tree. The authored harness remains under `verification/`; scoped
build logs and receipts are retained here. This is a local standalone
LaTeX check, not yet an actual upstream Stacks Make assembly.

The structural validator checks all 22 files for their allowed native
kind, one unit and one proof environment, namespaced unique labels,
resolved references, no custom manuscript macros, native label
collisions, the conditional-(I) and bounded-roof repairs, and the
absence of runtime files in the export tree. Its checks are not
described as 22 mathematical proof checks.

This worker fully read the final exported bytes of the first-resolution
proposition and the generic essential-image lemma. Their precise
hashes are recorded by the validator and in the actual-events table.
The other units are complete source-proof extractions plus the
explicitly reviewed generator adaptations; a full final-byte reading
of all 22 by this worker is not claimed. Root's separate final-unit
review and the proposed upstream assembly are distinct future events.

The actual-events table separately records the original five main
statement-only reconstructions, the later V1 source-aware audit,
the V2 and V3 delta reads, these two final native readings, and one
administrative cohort build/format event. No import event is inflated
into 22 re-proofs. All work is same-model and no human or formal
verification is implied.
