#!/usr/bin/env python3
"""Prepare paper 09 from its checked source draft; keep the source unchanged.

This script is a provenance-bearing initial editorial transformation. Later
mathematical edits are made to the resulting paper and recorded separately.
It refuses to overwrite an existing draft.
"""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / "VOL_III_B_CRYSTALS_work"
SOURCE = ROOT / "VOL_III_B_CRYSTALS_base/returns/POLISH_CRISTAUX/POLISH_CRISTAUX_checkpoint_50/workbench/papers/paper9/main.tex"
DEST = WORK / "papers/09_weak_formal/VOL_III_B_CRYSTALS_09_weak_formal.tex"
assert not DEST.exists(), "Initial draft already exists: edit it, do not overwrite it."
raw = SOURCE.read_text()
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == "c22de2f1d6c78ab7442d15aef93c0afeb300d29da5633751e3eff752a31126b6"
s = raw
s = s.replace(r"\documentclass[11pt]{article}", r"\documentclass[11pt,a4paper]{article}")
s = s.replace(r"\usepackage[margin=1.05in]{geometry}", r"\usepackage[textwidth=145mm,textheight=225mm,centering]{geometry}")
s = s.replace(r"\usepackage[authoryear,round]{natbib}\usepackage{xurl}", r"\usepackage{booktabs,enumitem}" + "\n" + r"\usepackage[authoryear,round]{natbib}\usepackage{xurl,xcolor}")
s = s.replace("allcolors=blue]", "allcolors=blue!50!black]")
s = s.replace(r"\newtheorem{theorem}{Theorem}[section]", r"\newtheorem{theorem}{Theorem}[section]" + "\n" + r"\newtheorem{maintheorem}{Theorem}" + "\n" + r"\renewcommand{\themaintheorem}{\Alph{maintheorem}}")
s = s.replace(r"\title{", r"\numberwithin{equation}{section}" + "\n" + r"\emergencystretch=2em" + "\n" + r"\title{", 1)
s = s.replace(r"\author{}\date{}", r"\author{}\date{30 November 2026}")
abstract = r"""Grothendieck proposed a site of flat weak formal nilpotent thickenings as a candidate for $p$-adic cohomology. For every smooth separated finite-type scheme over a perfect field, we identify rational structural-sheaf cohomology in degree one with rigid cohomology, without a global lift. Integral first cohomology is finite free over the Witt ring and injects into that rational group. For a smooth proper scheme it is the inverse limit of ordinary infinitesimal first cohomology modulo powers of $p$ and embeds in crystalline cohomology. Removing a strict normal-crossings divisor from a smooth proper geometrically connected scheme preserves integral first cohomology, in every dimension and characteristic and without a lift of the pair. The affine line has zero integral first cohomology but contains a countable direct sum of $K/W$ in integral second cohomology. Its finite-coefficient first groups contain compatible free submodules of countably infinite rank. The multiplicative group and a supersingular elliptic curve refute the proposed integral Monsky--Washnitzer and proper de Rham comparisons, even after tensoring cohomology with $K$. The proofs use all finite diagonal orders, detection on singular and nonreduced tests, and integral effectivity of compatible ordinary torsors. The mathematics and text are AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode, on 30 November 2026; no human has checked them."""
s = re.sub(r"\\begin\{abstract\}.*?\\end\{abstract\}", lambda _: "\\begin{abstract}\n" + abstract + "\n\\end{abstract}", s, count=1, flags=re.S)
start = s.index("The choice of thickenings")
end = s.index("Let $k$ be a perfect field", start)
opening = r"""This paper belongs to the series \emph{Cohomology and motives, II: crystals, the de Rham complex and descent}. The choice of thickenings and coefficients matters in a site intended to recover $p$-adic cohomology. In cote~7, archive sheet~17 (scan~18), Grothendieck proposes a weak-formal site; on sheet~18 (scan~19), he asks whether it recovers Monsky--Washnitzer cohomology on smooth affine schemes and de Rham cohomology, at least modulo torsion, on smooth proper lifts \citep{Grothendieck}. We show that the proposed site fails these tests with integral structural coefficients, including after tensoring its cohomology with the fraction field. With rational structural coefficients its first cohomology is rigid cohomology for every smooth separated scheme of finite type over a perfect field. Integral first cohomology is a finite free submodule of that rational group, even without properness; this inclusion need not become surjective after tensoring.

"""
s = s[:start] + opening + s[end:]
main = {
    "thm:affine", "thm:nolift", "thm:integral-rational-injection",
    "thm:general-integral-finiteness", "thm:affine-second-torsion",
    "thm:proper-integral-comparison", "thm:snc-boundary-restriction",
}
types = {
    "thm:rational": "proposition",
    "thm:smooth-rational": "proposition",
    "thm:proper-finiteness": "proposition",
    "thm:proper": "corollary",
    "thm:smooth-divisor-restriction": "corollary",
    "thm:curve-compactification": "corollary",
}
pattern = re.compile(r"\\begin\{(theorem|corollary|proposition)\}(\[[^\]]*\])?(\s*)\\label\{([^}]+)\}(.*?)\\end\{\1\}", re.S)
def change_environment(m):
    old, opt, space, label, body = m.groups()
    new = "maintheorem" if label in main else types.get(label, old)
    return "\\begin{" + new + "}" + (opt or "") + space + "\\label{" + label + "}" + body + "\\end{" + new + "}"
s = pattern.sub(change_environment, s)
assert s.count(r"\begin{maintheorem}") == 7
for label, typ in types.items():
    s = s.replace("Theorem~\\ref{" + label + "}", typ.title() + "~\\ref{" + label + "}")
    s = s.replace("Theorem \\ref{" + label + "}", typ.title() + " \\ref{" + label + "}")
labels = re.findall(r"\\label\{([^}]+)\}", s)
assert len(labels) == len(set(labels))
label_map = {}
for label in labels:
    prefix, name = label.split(":", 1)
    if label in types:
        prefix = {"proposition": "prop", "corollary": "cor"}[types[label]]
    label_map[label] = prefix + "-wf-" + name
for old, new in sorted(label_map.items(), key=lambda item: -len(item[0])):
    s = s.replace("{" + old + "}", "{" + new + "}")
s = re.sub(r"^% Included component .*\n", "", s, flags=re.M)
s = s.replace("We retain its statement and examples explicitly.", "Its explicit examples include nonrational missing points.")
method_start = s.index("The mathematics and text were produced by GPT-6 Astra Pro.")
method_end = s.index("\\small\n\\begin{thebibliography}", method_start)
method = r"""\subsection*{Methodology and availability}

The mathematics and text are AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode, on 30 November 2026. The accompanying records distinguish statement-only reconstructions from subsequent exposed proof review and retain rejected arguments with their precise failures. Source readings check the cited inputs; complete expert and newcomer readings and page inspection check the finished manuscript. No human has checked the mathematics or text. The text is dedicated to the public domain under CC0~1.0. Editable sources and accompanying records are prepared for \url{\workbenchurl} and \url{\recordurl}.

"""
s = s[:method_start] + method + s[method_end:]
DEST.parent.mkdir(parents=True, exist_ok=True)
DEST.write_text(s)
record = {
    "source": str(SOURCE.relative_to(ROOT)),
    "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "draft": str(DEST.relative_to(WORK)),
    "initial_draft_sha256": hashlib.sha256(DEST.read_bytes()).hexdigest(),
    "main_theorems_in_source_order": sorted(main, key=raw.index),
    "environment_changes": types,
    "label_map": label_map,
    "status": "EDITORIAL_DRAFT; independent rational comparison and final reviews pending",
    "changes": ["Common series typography and notation", "Seven lettered main theorems", "Short abstract and series identification", "Grothendieck's request paraphrased, direct quotation removed", "Correct current model, mode and date", "Existing proofs retained; no mathematical strengthening"]
}
receipt = WORK / "audits/root/VOL_III_B_CRYSTALS_weak_formal_editorial_preparation.json"
receipt.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"draft": str(DEST), "labels": len(labels), "main_theorems": 7, "sha256": record["initial_draft_sha256"]}, indent=2))
