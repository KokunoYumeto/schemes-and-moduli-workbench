#!/usr/bin/env python3
"""Integrate the independently reconstructed smooth-component boundary scope.

Run once from any directory. Exact input hashes prevent accidental replay or
editing of a later manuscript. This edits only the current own manuscript and
creates its own fragment/delta/receipt; immutable reconstruction files stay put.
"""
from pathlib import Path
from datetime import datetime, timezone
import difflib
import hashlib
import json

W = Path(__file__).resolve().parents[1]
P = W / "papers/09_weak_formal/VOL_III_B_CRYSTALS_09_weak_formal.tex"
R = W / "audits/root"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def require(value, message):
    if not value:
        raise ValueError(message)
require(sha(P) == "3680ae02d1cc90c51084bb05419667455f13849f412a2c43acbcc263826c9556",
        "Expected the fully reviewed 75-page candidate")
blind = W / "audits/boundary_scope/VOL_III_B_CRYSTALS_boundary_scope_blind_reconstruction.md"
require(sha(blind) == "f3eb04590efa2a2576b9cfb2829424c9ab897c31a28eb13df27b8a4a2fe069a9",
        "Independent stronger-scope freeze changed")
fragment = R / "VOL_III_B_CRYSTALS_weak_formal_local_gluing_variant.tex"
require(sha(fragment) == "fc599623c944cbb8179f4e9147c791a3628924676a87c3a243e50bceb3065c13",
        "Reviewed initial gluing fragment changed")
receipt = R / "VOL_III_B_CRYSTALS_weak_formal_boundary_scope_integration.json"
require(not receipt.exists(), "Integration receipt already exists")
old = P.read_text()
t = old
changes = []
def replace(before, after, count=1):
    global t
    require(t.count(before) == count, "Unexpected replacement count: "+before[:100])
    t = t.replace(before, after)
    changes.append({"old_start":before[:120], "matches":count})

replace("Removing a strict normal-crossings divisor from a smooth proper geometrically connected scheme preserves integral first cohomology, in every dimension and characteristic and without a lift of the pair.",
        "Removing a divisor whose reduced components are smooth preserves integral first cohomology on every smooth separated finite-type scheme, with no properness, transversality, dimension, characteristic, or global lifting restriction.")
replace("Removing a strict normal-crossings boundary creates no new\nintegral first-cohomology classes on this site.",
        "Removing a finite union of smooth boundary divisors creates no new\nintegral first-cohomology classes on this site.")
replace("holds in every dimension, includes the smooth-divisor and\ncurve cases, and allows intersections of boundary components.",
        "holds in every dimension, includes the smooth-divisor and\ncurve cases, and allows nontransverse intersections of components.")
start = t.index(r"\begin{maintheorem}[Restriction across a strict normal-crossings divisor]")
end = t.index(r"\end{maintheorem}", start) + len(r"\end{maintheorem}")
replace(t[start:end], r"""\begin{maintheorem}[Restriction across a union of smooth divisors]
\label{thm-wf-snc-boundary-restriction}
Let $X$ be a smooth separated finite-type scheme over
a perfect field $k$ of characteristic $p>0$. Let $D$ be a
reduced effective Cartier divisor whose finitely many
irreducible components $D_i$ are smooth Cartier divisors,
and put $j:U=X\setminus D\hookrightarrow X$.
The divisor may be empty or disconnected, and its components
need not meet transversely. On the site of
Definition~\ref{def-wf-site}, restriction is a canonical
$W(k)$-linear isomorphism
\[
 j^*:H^1(\CC_X,\OO)\xrightarrow{\ \sim\ }H^1(\CC_U,\OO).
\]
There is no properness, connectedness or dimension
assumption, restriction on $p$, or global $W(k)$-lift
hypothesis on $X$, the components, or their union.
The same conclusion holds with arbitrary positive
multiplicities on the same reduced support.
\end{maintheorem}

In particular, this includes every strict normal-crossings
divisor. Here strict normal crossings means that the components
are smooth Cartier divisors and, around every point, a
Zariski open neighborhood has an \'etale coordinate map in
which the components through that point are distinct coordinate
hyperplanes. The first proof treats this special case on a
proper ambient scheme; the local extension proof gives the
full statement.""")
replace(r"\begin{corollary}[The integral image across a strict normal-crossings divisor]",
        r"\begin{corollary}[The integral image across a union of smooth divisors]")
replace("Let $X$ be a smooth proper geometrically connected scheme over\na perfect field $k$ of characteristic $p>0$. Let $D$ be a\nsmooth effective Cartier divisor, possibly empty or disconnected,",
        "Let $X$ be a smooth separated finite-type scheme over\na perfect field $k$ of characteristic $p>0$. Let $D$ be a\nsmooth effective Cartier divisor, possibly empty or disconnected,")
replace("For the boundary restriction theorem, the additional classical inputs\nare elementary \\'etale algebra:",
        "For the ordinary proof of boundary restriction, the additional\nclassical inputs are elementary \\'etale algebra:")
replace("gluing and coefficient compatibility before proper effectivity\nis applied. Theorem~\\ref{thm-wf-snc-boundary-restriction} uses no",
        "gluing and coefficient compatibility before proper effectivity\nis applied. The general smooth-component assertion also uses local\nrigid localization and the lifted-pair Gysin theorem of\n\\citet[\\S2.3, Theorems~3.8 and~4.2, \\S\\S5.2--5.4]{Berthelot}.\nThose inputs are used on chosen smooth affine pair lifts;\nno general independence of Gysin maps from the lift is required.\nTheorem~\\ref{thm-wf-snc-boundary-restriction} uses no")
replace("This produces\nordinary finite-level extensions even on a nonproper ambient\nscheme; it makes no weak effectivity assertion there.",
        "This produces\nordinary finite-level extensions even on a nonproper ambient\nscheme. This ordinary construction alone does not give weak\neffectivity there.")
replace("For a strict normal-crossings boundary, first remove all pairwise",
        "For the proof on a proper strict normal-crossings pair, first\nremove all pairwise")
replace("intersection recover values on every weak test. This direct\nproof also yields the alteration proof of finite generation:",
        "intersection recover values on every weak test. A local assembly\nextends one smooth divisor at a time and glues specified overlap\nisomorphisms uniquely. Iteration on smooth open ambient schemes\nremoves a union of smooth divisors without any transversality\nassumption. This direct extension argument also yields the\nalteration proof of finite generation:")
replace(r"\section{Restriction across a strict normal-crossings divisor}",
        r"\section{Restriction across a union of smooth divisors}")
replace("We prove Theorem~\\ref{thm-wf-snc-boundary-restriction} by extending\nordinary infinitesimal torsors across the intersections of the\nboundary components.",
        "We first prove the proper strict normal-crossings case of\nTheorem~\\ref{thm-wf-snc-boundary-restriction} by extending ordinary\ninfinitesimal torsors across intersections. The residue argument\nthen removes properness, and its local assembly gives the theorem\nfor arbitrary intersections of smooth components.")
replace(r"\begin{proof}[Proof of Theorem~\ref{thm-wf-snc-boundary-restriction}]"+"\nWrite",
        r"\begin{proof}[The proper strict normal-crossings case of Theorem~\ref{thm-wf-snc-boundary-restriction}]"+"\nAssume that $X$ is proper and $D$ has strict normal crossings.\nWrite")
replace(r"\subsection{A direct proof through rigid residues}",
        r"\subsection{A direct proof through rigid residues}"+"\n"+r"\label{subsec-wf-rigid-residue-proof}")
replace("The preceding proof extends ordinary torsors at every finite\ncoefficient level. A second proof of the integral restriction\ntheorem extends a rational class first and then proves that its\nlocal integral structures extend.",
        "The preceding proof extends ordinary torsors at every finite\ncoefficient level. For strict normal crossings, a second proof\nextends a rational class first and then proves that its local\nintegral structures extend. This proof works on every smooth\nseparated finite-type ambient scheme.")
replace(r"\begin{proof}[Alternative proof of Theorem~\ref{thm-wf-snc-boundary-restriction}]"+"\nThe empty boundary",
        r"\begin{proof}[The strict normal-crossings case of Theorem~\ref{thm-wf-snc-boundary-restriction}]"+"\nAssume that $D$ has strict normal crossings; $X$ need not be proper.\nThe empty boundary")
replace("\\citet[\\S2.3, (2.3.1), Proposition~2.5, Theorem~3.8,\nand Corollaries~5.6--5.7]{Berthelot}.",
        "\\citet[\\S2.3, (2.3.1), Proposition~2.5, Theorems~3.8\nand~4.2, \\S\\S5.2--5.4, and Corollaries~5.6--5.7]{Berthelot}.")

v = fragment.read_text()
v = v.replace("one coordinate divisor at a time", "one smooth divisor at a time")
v = v.replace(r"\begin{proof}[Local variant of the proof of Theorem~\ref{thm-wf-snc-boundary-restriction}]",
              r"\begin{proof}[Proof of Theorem~\ref{thm-wf-snc-boundary-restriction} by local extension]")
cut = v.index("On a strict SNC chart")
v = v[:cut] + r"""Now let $E$ be one smooth effective Cartier divisor in any
smooth separated finite-type scheme $Y$. Cover $Y$ by the small
coordinate charts just used, together with charts disjoint from
$E$. The local extensions have specified identifications on
$Y\setminus E$. On each overlap they give an isomorphism over
that dense complement; Lemma~\ref{lem-wf-dense-open-full-faithfulness}
extends it uniquely. On triple overlaps the identity holds by
the same uniqueness. Zariski descent on $\CC_Y$ glues the torsors:
a base-open cover lifts to a cover of every weak test, since
its special quotient has nilpotent kernel and hence the same
underlying topological space. Refinement by affine dagger
localizations checks every object and every morphism.
This proves surjectivity for one smooth divisor; the same lemma
gives injectivity and uniqueness of all specified identifications.

For the general divisor in the theorem, list its smooth components
as $D_1,\ldots,D_s$ and put
\[
 X_0=X,\qquad
 X_j=X\setminus(D_1\cup\cdots\cup D_j)\quad(1\leq j\leq s).
\]
The restriction $D_j\cap X_{j-1}$ is a smooth effective Cartier
divisor on the smooth scheme $X_{j-1}$, possibly empty.
The single-divisor result gives an equivalence of integral
torsor groupoids from $X_{j-1}$ to $X_j$. Composing these
equivalences proves the claimed isomorphism from $X$ to $U$.
Intersections need not be transverse: only the smoothness of
each remaining divisor in its current open ambient scheme is
used. Restriction is $W$-linear, and its inverse is canonical.
Empty boundaries give the identity, disconnected schemes are
included, and positive multiplicities do not change the complement.
\end{proof}
"""
alternative = r"""
\begin{proof}[A local full-faithfulness argument for a smooth divisor]
For the case $T=S\setminus E$ with $E$ smooth, one can also
prove full faithfulness using only local lifted Gysin and the
degree-zero constants. Let a rational torsor on $S$ have a
specified section on $T$. On each small affine coordinate
chart $V$, local Gysin and localization make
$H^1_{\mathrm{rig}}(V/K)\to H^1_{\mathrm{rig}}(V\setminus E/K)$
injective. Theorem~\ref{thm-wf-nolift} therefore gives a section
on $V$. Its difference from the specified section on
$V\setminus E$ extends uniquely to $V$, by the degree-zero
constant-field formula in that theorem. Subtract this extension.
The adjusted sections agree on overlaps because their differences
are zero on the dense complement and degree-zero restriction is
injective. They glue uniquely. Applying this argument to the
torsor of isomorphisms proves rational full faithfulness.

For two integral torsors, rationally extend a specified integral
isomorphism on $T$. On a smooth chart lift $B$, choose integral
frames. The extended isomorphism is a function in $B[1/p]$
which becomes integral on $B\langle t^{-1}\rangle^\dagger$.
The saturation of Lemma~\ref{lem-wf-snc-pole-regularity}
makes it integral on $B$. Local weak maps from $B$ to any
allowed test show that the isomorphism is integral there too.
Rational uniqueness and $W$-flatness give integral uniqueness.
Thus this case does not require the general support-vanishing
argument or the integral coefficient injection.
\end{proof}

"""
mark = r"\begin{proof}[Proof of Theorem~\ref{thm-wf-snc-boundary-restriction} by local extension]"
require(v.count(mark) == 1, "Local proof marker")
v = v.replace(mark, alternative + mark)
variant_path = R / "VOL_III_B_CRYSTALS_weak_formal_local_gluing_variant_v2.tex"
require(not variant_path.exists(), "New variant already exists")
replace(r"\subsection{An alteration proof of integral finiteness}",
        v.rstrip()+"\n\n"+r"\subsection{An alteration proof of integral finiteness}")
replace("normal-crossings boundary. Over a finite\nseparable extension $l/k$, $Z$ can be taken\ngeometrically connected. The direct proof of\nTheorem~\\ref{thm-wf-snc-boundary-restriction}\nidentifies the integral group on $Y$ with\nthe finite $W(l)$-module on $Z$, hence with\na finite $W(k)$-module.",
        "normal-crossings boundary. Over the perfect\nfield $k$, regularity gives smoothness; the\nstrictness convention is \\citet[\\S\\S2.4 and~2.10,\npp.~55--56]{DeJong}.\nTheorem~\\ref{thm-wf-snc-boundary-restriction}\nidentifies the integral group on $Y$ with\nthe finite $W(k)$-module on $Z$. Geometric\nconnectedness of $Z$ is not required.")
replace("For complements of strict normal-crossings effective Cartier\ndivisors in smooth proper geometrically connected schemes,\nTheorem~\\ref{thm-wf-snc-boundary-restriction} and\nCorollary~\\ref{cor-wf-snc-integral-image} identify that image with\nthe restriction of the proper integral image.",
        "For complements of effective Cartier divisors with smooth reduced\ncomponents in any smooth separated finite-type ambient scheme,\nTheorem~\\ref{thm-wf-snc-boundary-restriction} and\nCorollary~\\ref{cor-wf-snc-integral-image} identify that image with\nthe restriction of the ambient integral image. When the ambient\nscheme is proper, this is its proper integral image.")
replace("The boundary theorem uses the stated strict normal-crossings\ncoordinates. It asserts no extension for general singular\nboundary, no descent from a merely \\'etale-local normal-crossings\npresentation, and no higher-degree comparison.",
        "The general boundary theorem requires smooth reduced Cartier\ncomponents, with no transversality assumption. It asserts no\nextension across a singular irreducible component, no descent\nfrom a merely \\'etale-local normal-crossings presentation,\nand no higher-degree comparison.")
replace("Witt level. The passage to an integral weak torsor still uses\nproperness of the final ambient scheme.",
        "Witt level. Its ordinary inverse-limit construction uses\nproperness of the final ambient scheme for weak effectivity;\nthe separate local boundary argument does not.")

require(t.count(r"\label{lem-wf-dense-open-full-faithfulness}") == 1,
        "New supporting lemma must occur once")
require(t.count(r"\label{subsec-wf-rigid-residue-proof}") == 1,
        "Referenced residue subsection label must occur once")
variant_path.write_text(v)
P.write_text(t)
delta = R / "VOL_III_B_CRYSTALS_weak_formal_boundary_scope_integration.patch"
delta.write_text("".join(difflib.unified_diff(
    old.splitlines(True), t.splitlines(True),
    fromfile="reviewed_75page_candidate.tex", tofile=P.name)))
receipt.write_text(json.dumps({
    "date_utc":datetime.now(timezone.utc).isoformat(),
    "checker":"GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026",
    "prior_tex_sha256":hashlib.sha256(old.encode()).hexdigest(),
    "new_tex_sha256":sha(P),
    "independent_record":str(blind.relative_to(W)),
    "independent_sha256":sha(blind),
    "initial_fragment_sha256":sha(fragment),
    "new_fragment":str(variant_path.relative_to(W)),
    "new_fragment_sha256":sha(variant_path),
    "delta":str(delta.relative_to(W)),
    "delta_sha256":sha(delta),
    "changes":changes,
    "decision":"Adopt the directly deduced finite smooth-component boundary form. Preserve proper strict-SNC ordinary proof and strict-SNC global-rational proof as useful subcase arguments; print complete local extension and iteration, plus distinct local full-faithfulness argument.",
    "scope_limit":"No singular irreducible boundary, arbitrary closed subset, merely etale-local component descent, or higher cohomological comparison asserted.",
    "remaining_gates":"Exact integration/expert comparison, rebuilt PDF, final page and newcomer inspection, records and filing."
}, indent=2)+"\n")
print(json.dumps({"tex_sha256":sha(P),"fragment_sha256":sha(variant_path),
                  "delta_sha256":sha(delta),"changes":len(changes)},indent=2))
