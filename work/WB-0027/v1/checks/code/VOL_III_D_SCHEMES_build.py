#!/usr/bin/env python3
"""Build one standalone paper; repair incomplete local TeX caches if necessary.

Usage: python VOL_III_D_SCHEMES_build.py PATH/TO/PAPER.tex [--scratch PATH]
Expected: a PDF, a build record and no unresolved references or overfull boxes
larger than 2 pt. External TeX package files are never copied into the return.
"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess


def run(args, cwd=None, env=None):
    p = subprocess.run(args, cwd=cwd, env=env, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tex', type=Path)
    ap.add_argument('--scratch', type=Path, default=Path('/tmp/vol_iii_d_tex'))
    ns = ap.parse_args()
    tex = ns.tex.resolve()
    scratch = ns.scratch.resolve()
    scratch.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    # A visible article.cls does not imply that generated formats or BibTeX
    # styles are indexed. Probe each resource needed by the standalone papers.
    probes = [run(['kpsewhich', name], env=env)
              for name in ('article.cls', 'pdflatex.fmt', 'plainnat.bst')]
    repair = any(probe.returncode != 0 for probe in probes)
    if repair:
        # Debian package trees can exist with dangling generated-cache links.
        # Use filesystem searches and regenerate only a task-local format.
        local = scratch / 'texmf'
        var = scratch / 'texmf-var'
        conf = scratch / 'texmf-config'
        for d in (local, var, conf):
            d.mkdir(exist_ok=True)
        env['TEXMF'] = '{' + ','.join(map(str, [local, var,
            Path('/usr/share/texlive/texmf-dist'), Path('/usr/share/texmf')])) + '}'
        env['TEXMFVAR'] = str(var)
        env['TEXMFCONFIG'] = str(conf)
        fmt_dir = var / 'web2c/pdftex'
        fmt_dir.mkdir(parents=True, exist_ok=True)
        if not (fmt_dir / 'pdflatex.fmt').exists():
            p = run(['pdftex', '-ini', '-etex', '-interaction=nonstopmode',
                     '-halt-on-error', '-jobname=pdflatex',
                     '-progname=pdflatex', 'pdflatex.ini'], cwd=fmt_dir, env=env)
            (scratch / 'format_build.log').write_text(p.stdout)
            if p.returncode:
                raise RuntimeError(p.stdout[-6000:])
        map_dir = local / 'fonts/map/pdftex'
        map_dir.mkdir(parents=True, exist_ok=True)
        maps = []
        for name in ('lm.map', 'cm.map', 'cmextra.map', 'symbols.map', 'rsfs.map', 'euler.map'):
            p = run(['kpsewhich', name], env=env)
            if p.returncode == 0 and p.stdout.strip():
                maps.append(Path(p.stdout.strip()).read_text())
        (map_dir / 'pdftex.map').write_text('\n'.join(maps))
    p = run(['latexmk', '-pdf', '-interaction=nonstopmode', '-halt-on-error',
             '-g', tex.name], cwd=tex.parent, env=env)
    (tex.parent / (tex.stem + '_build.log')).write_text(p.stdout)
    log_path = tex.with_suffix('.log')
    log = log_path.read_text(errors='replace') if log_path.exists() else ''
    overfull = [float(x) for x in re.findall(r'Overfull \\[hv]box \(([0-9.]+)pt', log)]
    unresolved = bool(re.search(r'There were undefined references|Citation .* undefined|Reference .* undefined', log))
    rec = {'paper': tex.name, 'command': 'latexmk -pdf -interaction=nonstopmode -halt-on-error -g ' + tex.name,
           'engine': run(['pdflatex', '--version']).stdout.splitlines()[0],
           'task_local_cache_repair': repair, 'exit_code': p.returncode,
           'pdf_exists': tex.with_suffix('.pdf').exists(), 'overfull_pt': overfull,
           'overfull_above_2pt': sum(x > 2 for x in overfull),
           'unresolved_references_or_citations': unresolved}
    (tex.parent / (tex.stem + '_build.json')).write_text(json.dumps(rec, indent=2) + '\n')
    print(json.dumps(rec, indent=2))
    if p.returncode:
        print(p.stdout[-5000:])
    raise SystemExit(1 if p.returncode or not rec['pdf_exists'] or unresolved or rec['overfull_above_2pt'] else 0)


if __name__ == '__main__':
    main()
