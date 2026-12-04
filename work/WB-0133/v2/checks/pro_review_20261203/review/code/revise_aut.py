#!/usr/bin/env python3
"""Apply the checked stage-2 revision to the supplied posted AUT source."""
from pathlib import Path
import difflib
import hashlib
import re
import sys

check_only = sys.argv[1] == "--check-delivered"
if check_only:
    dest = Path(sys.argv[2]).resolve()
    delivered = (dest / "paper.tex").read_text()
    # Reverse the delivered unified diff in memory. This permits a clean-folder
    # rerun without returning a forbidden unchanged copy of the posted source.
    revised_lines = delivered.splitlines(True)
    difference = (dest / "changes.diff").read_text().splitlines(True)
    restored, position, index = [], 0, 0
    while index < len(difference):
        header = re.match(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", difference[index])
        if not header:
            index += 1
            continue
        start = int(header.group(3)) - 1
        restored.extend(revised_lines[position:start])
        position = start
        index += 1
        while index < len(difference) and not difference[index].startswith("@@ "):
            line = difference[index]
            if line.startswith(" "):
                assert revised_lines[position] == line[1:]
                restored.append(line[1:])
                position += 1
            elif line.startswith("+"):
                assert revised_lines[position] == line[1:]
                position += 1
            elif line.startswith("-"):
                restored.append(line[1:])
            else:
                raise ValueError("Unsupported diff line: " + line)
            index += 1
    restored.extend(revised_lines[position:])
    original = "".join(restored)
else:
    base = Path(sys.argv[1]).resolve()
    dest = Path(sys.argv[2]).resolve()
    original = (base / "VOL_I_B_SECTIONS_papers__supplement_2026-12-02_1731UTC/REVIEW_LETTERS/NONE/E_S6_AUT/ours/paper.tex").read_text()
text = original

def replace(old, new):
    global text
    assert old in text, old[:120]
    text = text.replace(old, new)

replace("CC0 1.0. Version 1.", "CC0 1.0. Version 2.")
replace("(GPT-6 Astra, ChatGPT Pro mode)", "(GPT-6 Astra (OpenAI), ChatGPT Pro mode)")
replace("\\date{Version 1, 2 December 2026", "\\date{Version 2, 3 December 2026")
start = text.index("\\begin{abstract}")
end = text.index("\\end{abstract}", start) + len("\\end{abstract}")
abstract = r"""\begin{abstract}
\noindent
Every compact connected complex threefold with vanishing second Betti number,
positive Euler characteristic and a nonconstant meromorphic function has
holomorphic algebraic reduction to the projective line, with complex two-tori
as general fibres and no horizontal hypersurfaces. We prove this by excluding
Hopf fibres from the alternative following Campana, Demailly and Peternell.
The identity component of the automorphism group is abelian: it acts fibrewise
by translations, or has dimension one and the algebraic reduction has exactly
two critical values. For complex structures on the six-sphere, this extends
Huckleberry, Kebekus and Peternell's nonhomogeneity conclusion to algebraic
dimension one and gives uncountably many pairwise nonisomorphic point
blow-ups on the smooth manifold underlying complex projective three-space.
The proof uses rational cohomology and imposes no torsion restriction on
integral cohomology. The paper was produced by Claude Opus 5.5 (Anthropic),
at effort max, on 1 December 2026, and revised and checked by GPT-6 Astra
(OpenAI), ChatGPT Pro mode, on 3 December 2026; no human has checked it.
\end{abstract}"""
text = text[:start] + abstract + text[end:]
replace("Let $X$ be a compact complex threefold with $H^1(X,\\Z)=H^2(X,\\Z)=0$, $e(X)>0$ and $a(X)>0$;", "Let $X$ be a compact connected complex threefold with $b_2(X)=0$, $e(X)>0$ and $a(X)>0$;")
replace("Without the condition on the Euler number Hopf surfaces do occur", "The integral cohomology groups may have torsion. Indeed $b_2(X)=0$ and $e(X)>0$ force $b_1(X)=b_3(X)=0$ and $e(X)=2$, and the proof uses only this rational vanishing.\n\nWithout the condition on the Euler number Hopf surfaces do occur")
replace("\\section{The general fibre}", r"""\section{Proof overview}

The theorem on nonholomorphic meromorphic maps reduces positive algebraic
dimension to a holomorphic fibration over the projective line. Its general
fibre is a torus or a Hopf surface. In the Hopf case, the component count
from rational cohomology forces every fibre to have irreducible support.
Anticanonical sections then produce a horizontal divisor. Twisting by this
divisor kills the second and third tangent-cohomology groups; a negative
twist kills the zeroth. Generic vanishing on the Picard component and
Riemann--Roch contradict positive Euler characteristic.

For automorphisms, a nontrivial action on the base leaves exactly two
critical values and makes the smooth torus family isotrivial. The integral
monodromy has a fixed elliptic subtorus. Its invariant translation field
cannot extend with a zero at either end: such an extension would give a
nontrivial compact complex torus action with a fixed point. It also cannot
extend across both ends without poles, since positive Euler characteristic
forces a fixed point on the compact total space. These observations make
the corresponding eigenline of the relative tangent direct image negative.
The other eigenline is treated by a finite root base change, or by the
nilpotent monodromy map. Thus no global vertical vector field survives
when the base action is nontrivial.

\section{The general fibre}""")
replace("The Chern classes of $M_+$ and $M_-$ are torsion. Passing to multiples of $n$, $a$ and $n'$ we may assume that they are zero, so that both bundles lie in the connected complex Lie group $\\Pic^0(X)$.", "The Chern classes of $\\OO(H)$ and $f^*\\OO(1)$ are torsion. Choose $n$ sufficiently large and divisible by the order of $c_1(\\OO(H))$; the fibrewise vanishing persists when $n$ increases. Then choose $a$ sufficiently large and divisible by the order of $c_1(f^*\\OO(1))$. Likewise choose $n'$ sufficiently large with $n'c_1(\\OO(H))=0$. Thus $c_1(M_+)=c_1(M_-)=0$, so both bundles lie in the connected complex Lie group $\\Pic^0(X)$.")
replace("By Poincar\\'e duality $b_1=b_2=0$ and $e(X)=2-b_3(X)$ with $b_3$ even, so $b_3(X)=0$ and $X$ is a rational homology sphere with $e(X)=2$.", "Poincar\\'e duality and $b_2(X)=0$ give $e(X)=2-2b_1(X)-b_3(X)$. The nondegenerate alternating pairing on $H^3(X,\\Q)$ makes $b_3(X)$ even. Since $e(X)>0$, one has $b_1(X)=b_3(X)=0$ and $e(X)=2$. Thus $X$ is a rational homology sphere.")
replace("Next, some power $K_F^{-k}$, $k\\ge1$, has a nonzero section for every smooth fibre.", "Next, some power $K_F^{-k}$, $k\\ge1$, has a nonzero section for every Hopf fibre, hence for uncountably many smooth fibres.")
replace("Here $k$ can be taken to be the same for uncountably many fibres, and then for all smooth ones by semicontinuity.", "There are countably many possible positive integers $k$, so one fixed $k$ works on an uncountable set of fibres. The locus of nonvanishing is a closed analytic subset of the connected smooth base locus by proper semicontinuity. A proper analytic subset of a Riemann surface is discrete and countable; consequently this locus is the whole smooth base.")
replace("whose Chern class is zero, because $H^2(X,\\Z)=0$. But $F$ is a K\\\"ahler manifold.", "whose Chern class is zero in rational cohomology, because $H^2(X,\\Q)=0$. This is impossible on the K\\\"ahler surface $F$: its integral against a K\\\"ahler class would be both zero and strictly positive.")
replace("\\begin{remark}\nThe proof gives more: in a compact complex threefold with $H^1(X,\\Z)=H^2(X,\\Z)=0$ and a holomorphic algebraic reduction", "\\begin{remark}\\label{remark-s6aut-hopf-sign}\nThe proof gives more: in a compact connected complex threefold with $b_2(X)=0$ and a holomorphic algebraic reduction")
replace("Let a compact complex torus $E$ act holomorphically on a connected normal complex space $U$. If $E$ fixes a point at which $U$ is smooth, the action is trivial.", "Let a compact connected complex torus $E$ act holomorphically on a connected reduced complex space $U$. If $E$ fixes one point, the action is trivial.")
replace("The representation of $E$ on the tangent space at the fixed point is holomorphic, hence trivial. A compact group of holomorphic maps is linearizable at a fixed point (Cartan). So $E$ acts trivially near the point, and therefore on $U$, which is irreducible.", r"""The fixed-point locus is closed. Let $p$ be any fixed point, and choose a neighbourhood $W$ of $p$ with a closed local holomorphic embedding into an open subset of $\C^n$. Compactness of $E$ and continuity of the action give a neighbourhood $U_p$ of $p$ with $E\cdot U_p\subset W$. For $x\in U_p$, compose its holomorphic orbit map $E\to W$ with each coordinate of the embedding. These holomorphic functions on the compact connected complex manifold $E$ are constant. The orbit map is therefore constant, and $x$ is fixed. The fixed-point locus is open as well as closed, so it is all of connected $U$. Reducedness identifies the resulting pointwise identity with the identity holomorphic map.""")
replace("As $e(X)=2$, the compact connected group $E$ has a fixed point, and this is a contradiction as before.", "As $e(X)=2$, this action has a fixed point. Indeed choose a real one-parameter subgroup dense in $E$. If the action had no fixed point, its generating real vector field would have no zero, contrary to the Poincar\\'e--Hopf theorem. This is a contradiction as before.")
replace("Hence $b$ is a root of unity; let $N$ be its order.", "Thus $b+\\bar b$ is an integer in $[-2,2]$, and $|b|=1$. Since $b\\ne1$, it is a root of unity of order $N\\in\\{2,3,4,6\\}$.")
replace("It fixes the points of $\\zeta=0$, and $U'$ is smooth at some of them because it is normal. This contradicts", "It fixes every point of the nonempty central fibre $\\zeta=0$. This contradicts")
replace("\\begin{remark}\nIn case \\textup{(b)}", "\\begin{remark}\\label{remark-s6aut-two-fibre-components}\nIn case \\textup{(b)}")
replace("GPT-6 Astra (OpenAI, ChatGPT Pro mode)", "GPT-6 Astra (OpenAI), ChatGPT Pro mode")
replace("The text is dedicated to the public domain (CC0 1.0).", "This review by GPT-6 Astra (OpenAI), ChatGPT Pro mode, on 3 December 2026 checked every proof in this paper, weakened the cohomological hypothesis to $b_2(X)=0$, proved the fixed-point lemma for connected reduced complex spaces, and made the torsion-twist and semicontinuity steps explicit. A separate instance of the same model independently reconstructed the Betti-number and component-count arguments and then made a targeted check of the eigenbundle proof; this is not represented as a complete independent re-proof of that proof. The text is dedicated to the public domain (CC0 1.0).")
for old, new in {
    "thm:torus": "theorem-s6aut-torus",
    "thm:aut": "theorem-s6aut-automorphisms",
    "cor:ah": "corollary-s6aut-not-almost-homogeneous",
    "cor:p3": "corollary-s6aut-blowups",
    "lem:krull": "lemma-s6aut-divisor-vanishing",
    "prop:hor": "proposition-s6aut-horizontal",
    "lem:fix": "lemma-s6aut-compact-fixed-point",
    "eq:count": "equation-s6aut-component-count",
    "sec:torus": "section-s6aut-torus",
    "sec:ah": "section-s6aut-actions",
}.items():
    text = text.replace("{" + old + "}", "{" + new + "}")
if check_only:
    assert text == delivered, "Revision reconstructed from the diff differs"
    print("PASS: delivered source reproduced exactly from its reverse diff")
    print("posted_source_sha256=" + hashlib.sha256(original.encode()).hexdigest())
    print("revised_source_sha256=" + hashlib.sha256(text.encode()).hexdigest())
else:
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "paper.tex").write_text(text)
    (dest / "changes.diff").write_text("".join(difflib.unified_diff(original.splitlines(True), text.splitlines(True), fromfile="posted/2612.00161v1/paper.tex", tofile="next_version/2612.00161v2/paper.tex")))
    print("Wrote", dest / "paper.tex", "and changes.diff")
