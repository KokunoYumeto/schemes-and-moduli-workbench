#!/usr/bin/env python3
"""Record the performed bounded visual review and seal integration metadata.

The visual observations below were made on the seven named final PNGs. This
script records those observations; it does not itself perform a visual review.
The actual PDF, upstream source copy and raw build logs remain in scratch.
"""
from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
D = BASE / 'deliverables'
OUT = D / 'records/native_assembly/proposed210'
SNAPSHOT = 'proposed-210-34a617170b58'
DEST = OUT / SNAPSHOT
WORK = BASE / 'work/native_assembly/proposed210' / SNAPSHOT
WHO = ('GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed '
       'by runtime; 29–30 November2026')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def dump(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def seal(stamp):
    build = read(DEST / 'build.json')
    integrity = read(DEST / 'final_integrity.json')
    assembly = read(DEST / 'assembly.json')
    assert build['pdf_sha256'] == integrity['final_pdf_sha256']
    assert sha(DEST / 'build.json') == integrity['final_build_sha256']
    assert sha(DEST / 'assembly.json') == integrity['final_assembly_sha256']
    pdf = WORK / 'upstream/vol-iii-d-schemes.pdf'
    assert sha(pdf) == build['pdf_sha256']
    rendered = read(WORK / 'visual_final/rendered_pages.json')
    pages = [1, 133, 151, 155, 167, 175, 180]
    assert [r['page'] for r in rendered] == pages
    for row in rendered:
        assert sha(BASE / row['path']) == row['sha256']
    observations = {
        1: 'Wrapper introduction now has the two required spaces; title, contents, first lemma, equation and margins are readable.',
        133: 'The accepted188-to-proposedXIX boundary is readable; the first proposed lemma begins normally, with intact equations and reference boxes.',
        151: 'The first-resolution context and displayed equations fit within the body, with legible subscripts, arrows and condition (I).',
        155: 'The second-resolution ending and relative-Ext lemma beginning have legible equations, intact margins and resolved reference numbers.',
        167: 'The spectral-sequence conclusion and essential-image lemma beginning are readable; formulas and hyperlink boxes do not obscure text.',
        175: 'The final example context and its displayed equations remain readable and inside the page body.',
        180: 'The final bibliography entries, numeric labels and hanging indentation are readable, with no clipping observed.',
    }
    visual = {
        'recorded_at_utc': stamp, 'snapshot': SNAPSHOT,
        'reviewer': WHO, 'pdf_sha256': build['pdf_sha256'],
        'total_pdf_pages': 180, 'visually_inspected_final_pages': pages,
        'visually_inspected_final_page_count': 7,
        'unviewed_final_page_count': 173,
        'unviewed_final_pages': [p for p in range(1, 181) if p not in pages],
        'method': 'The worker opened each rendered PNG with view_image and inspected its layout. Rendering used pdftoppm at 110 dpi.',
        'observations': [{'page': p, 'finding': observations[p]} for p in pages],
        'rendered_page_artifacts': rendered,
        'result': 'PASS for the seven named pages; no whole-PDF visual claim.',
        'diagnostic_scope': 'The entire final TeX log has no overfull, undefined-reference/citation, duplicate-label or duplicate-destination diagnostics. This is separate from visual review.',
        'initial_trial_review': 'Only initial page 1 was visually inspected; it exposed two missing spaces in authored wrapper prose. The successful initial Make trial and PDF remain preserved separately.',
        'mathematical_review': False, 'new_proof_events': 0,
        'source_credit_review': False,
    }
    dump(DEST / 'visual_review.json', visual)

    first = read(OUT / 'initial_clean_trial/build.json')
    events = [
        ['NATIVE210-MAKE-01', first['finished_at_utc'], 'upstream_make_build',
         'Fresh registered-copy extension target; accepted188 plus stagedXIX22; 118 auxiliary targets executed.',
         'PASS: exit0, 180 pages, all118 prerequisites; wrapper prose spacing subsequently corrected.',
         'checks/records/native_assembly/proposed210/initial_clean_trial/build.json'],
        ['NATIVE210-MAKE-02', build['finished_at_utc'], 'upstream_make_build',
         'Same210 unit bytes; final two-space wrapper correction; 2 auxiliary targets re-executed and all118 remain complete.',
         'PASS: exit0, 180 pages; zero unresolved refs/cites, overfull boxes, duplicate labels/destinations.',
         str((DEST / 'build.json').relative_to(D))],
        ['NATIVE210-BYTES-01', integrity['verified_at_utc'], 'byte_and_hash_verification',
         'All210 embedded intervals; all337 guards; all240 assembly inputs; all154 pinned source files; original53 and successor30 sealed files.',
         'PASS: no accepted/staged unit, central record or attached source mutation.',
         str((DEST / 'final_integrity.json').relative_to(D))],
        ['NATIVE210-VISUAL-01', stamp, 'bounded_pdf_visual_review',
         'Final pages1,133,151,155,167,175,180 only; 173 final pages unviewed.',
         'PASS for named pages; no whole-PDF or mathematical review claim.',
         str((DEST / 'visual_review.json').relative_to(D))],
    ]
    with (DEST / 'integration_events.tsv').open('w', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(['event_id', 'occurred_at_utc', 'event_type', 'scope',
                         'result', 'evidence', 'worker', 'proof_status_effect'])
        for row in events:
            writer.writerow(row + [WHO, 'none; integration metadata only'])

    handoff = f'''# Proposed 210-unit native integration handoff

Sealed {stamp}. Current worker: {WHO}.

## Result and precise status

The actual registered-copy upstream Makefile target for the single volume
extension passed on 188 accepted units plus 22 immutable staged Paper XIX units.
The final PDF has **180 pages**. It has no undefined references or citations,
overfull boxes, multiply-defined labels, or duplicate PDF destinations in the
final TeX log. This is proposed integration verification. It does not accept or
centrally publish the 22 additions and creates no mathematical proof event.

The final `build.json` is stable, SHA256 `{sha(DEST / 'build.json')}`.
The final scratch PDF SHA256 is `{build['pdf_sha256']}`.
The extension source SHA256 is `{assembly['chapter_sha256']}`.

## Actual builds and preserved history

The initial fresh serial Make run finished {first['finished_at_utc']}, exit0.
It executed all118 auxiliary targets. Its 180-page PDF was compiler-clean.
Visual inspection of initial page1 identified two missing word spaces in the
authored wrapper introduction. The initial build metadata, exact wrapper/helper
bytes and scratch PDF are preserved in `initial_clean_trial`; this was a
successful build with a bounded prose-layout correction, not a failed Make run.

The final run finished {build['finished_at_utc']}, exit0. It re-executed **2**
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
python checks/code/VOL_III_D_SCHEMES_native_assembly_proposed210.py build --snapshot {SNAPSHOT} --jobs 1
python checks/code/VOL_III_D_SCHEMES_native_assembly_proposed210.py collect --snapshot {SNAPSHOT}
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
'''
    (DEST / 'final_handoff.md').write_text(handoff)

    dump(OUT / 'LATEST.json', {
        'snapshot': SNAPSHOT,
        'status': 'PROPOSED210 integration PASS; actual Make and exact byte checks complete; seven-page visual scope only; central acceptance pending',
        'build_sha256': sha(DEST / 'build.json'),
        'integrity_sha256': sha(DEST / 'final_integrity.json'),
        'visual_review_sha256': sha(DEST / 'visual_review.json'),
        'new_mathematical_checks': 0, 'central_mutations': False,
    })
    excluded = {'completion_receipt.json', 'completion_receipt.sha256'}
    paths = [p for p in OUT.rglob('*') if p.is_file()
             and not (p.parent == DEST and p.name in excluded)]
    paths += [D / 'code' / name for name in [
        'VOL_III_D_SCHEMES_prepare_proposed210.py',
        'VOL_III_D_SCHEMES_native_assembly_proposed210.py',
        'VOL_III_D_SCHEMES_verify_proposed210.py',
        'VOL_III_D_SCHEMES_seal_proposed210.py',
    ]]
    artifacts = [{'path': str(p.relative_to(D)), 'sha256': sha(p),
                  'bytes': p.stat().st_size} for p in sorted(set(paths))]
    receipt = {
        'sealed_at_utc': stamp, 'status': 'PROPOSED210 integration PASS; not accepted210',
        'current_worker': WHO, 'snapshot': SNAPSHOT,
        'accepted_input_units': 188, 'proposed_paper19_units': 22,
        'embedded_byte_intervals_verified': 210,
        'guard_paths_verified': 337, 'original_source_files_verified': 154,
        'original_export_stage_files': 53, 'successor_stage_files': 30,
        'actual_make_attempts': 2, 'failed_actual_make_attempts': 0,
        'fresh_auxiliary_targets_executed': 118,
        'final_incremental_auxiliary_targets_executed': 2,
        'final_auxiliary_prerequisites_complete': 118,
        'final_pdf_pages': 180, 'final_pdf_sha256': build['pdf_sha256'],
        'final_build_sha256': sha(DEST / 'build.json'),
        'final_integrity_sha256': sha(DEST / 'final_integrity.json'),
        'final_visual_review_sha256': sha(DEST / 'visual_review.json'),
        'visual_pages': pages, 'unviewed_page_count': 173,
        'artifact_count': len(artifacts), 'artifacts': artifacts,
        'accepted_unit_mutations': 0, 'staged_unit_mutations': 0,
        'central_mutations': 0, 'attached_source_mutations': 0,
        'new_mathematical_checks': 0, 'new_same_links': 0, 'new_tags': 0,
        'remaining_gate': 'Parent acceptance and guarded central Paper XIX commit; no whole-PDF visual review claimed or required for this scoped integration trial.',
    }
    dump(DEST / 'completion_receipt.json', receipt)
    (DEST / 'completion_receipt.sha256').write_text(
        sha(DEST / 'completion_receipt.json') + '  completion_receipt.json\n')
    print(json.dumps({
        'sealed_artifacts': len(artifacts),
        'handoff_sha256': sha(DEST / 'final_handoff.md'),
        'receipt_sha256': sha(DEST / 'completion_receipt.json'),
        'visual_sha256': sha(DEST / 'visual_review.json'),
        'events_sha256': sha(DEST / 'integration_events.tsv'),
    }, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--sealed-at', default=datetime.datetime.now(
        datetime.timezone.utc).isoformat())
    seal(parser.parse_args().sealed_at)
