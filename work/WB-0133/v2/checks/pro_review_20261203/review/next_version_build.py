#!/usr/bin/env python3
"""Build paper.tex three times, repairing an uninitialized local TeX install.

No network access or packages are installed. A standard initialized TeX Live
installation is used directly. The fallback covers the Debian layout supplied
with the review environment; all generated format and map files are temporary.
"""
from pathlib import Path
import json
import os
import re
import subprocess
import tempfile

root = Path(__file__).resolve().parent
environment = os.environ.copy()

def command(args, filename, cwd=root):
    result = subprocess.run(args, cwd=cwd, env=environment,
                            text=True, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT)
    (root / filename).write_text(result.stdout)
    if result.returncode:
        raise RuntimeError(f"Command failed; see {root / filename}")
    return result.stdout

probe = subprocess.run(["kpsewhich", "pdflatex.fmt"], env=environment,
                       text=True, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
with tempfile.TemporaryDirectory(prefix="s6-aut-tex-") as temporary:
    if probe.returncode or not probe.stdout.strip():
        cache = Path(temporary)
        environment.update({
            "TEXMF": "{/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}",
            "TEXMFVAR": str(cache),
            "TEXFORMATS": str(cache) + ":",
            "TEXFONTMAPS": str(cache) + ":",
        })
        command(["pdftex", "-ini", "-etex", "-interaction=nonstopmode",
                 "-halt-on-error", "-jobname=pdflatex", "-progname=pdflatex",
                 "pdflatex.ini"], "format-initialization.log", cwd=cache)
        maps = [Path("/usr/share/texmf/fonts/map/dvips/lm/lm.map")]
        maps += sorted(Path("/usr/share/texlive/texmf-dist/fonts/map/dvips/amsfonts").glob("*.map"))
        seen, lines = set(), []
        for fontmap in maps:
            for line in fontmap.read_text().splitlines():
                if not line.strip() or line.lstrip().startswith("%"):
                    continue
                key = line.split()[0]
                if key not in seen:
                    seen.add(key)
                    lines.append(line)
        (cache / "pdftex.map").write_text("\n".join(lines) + "\n")
    for pass_number in range(1, 4):
        command(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "paper.tex"],
                f"build_pass{pass_number}.txt")

log = (root / "paper.log").read_text(errors="replace")
boxes = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log)]
undefined = bool(re.search(r"undefined references|Reference .* undefined|Citation .* undefined", log))
if max(boxes, default=0) > 2 or undefined:
    raise RuntimeError("The final build failed the box/reference quality gate")
summary = {"passes": 3, "overfull_count": len(boxes),
           "max_overfull_pt": max(boxes, default=0), "undefined_references": undefined,
           "output": "paper.pdf", "pdf_bytes": (root / "paper.pdf").stat().st_size}
print(json.dumps(summary, indent=2))
