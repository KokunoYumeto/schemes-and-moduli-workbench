"""Prepare the ordinary-crystals manuscript from the checked inherited draft.

The source is our attached draft, not a third-party source.  The changes include
the independent completed-graph argument, exact source corrections, and this
series' front matter and labels.  Original source bytes are not redistributed.
"""
from pathlib import Path
import re

W = Path(__file__).resolve().parents[1]
B = W.parent / 'VOL_III_B_CRYSTALS_base'
source = B / 'returns/POLISH_CRISTAUX/POLISH_CRISTAUX_checkpoint_50/workbench/papers/paper7/main.tex'
old = source.read_text()

front = r'''\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern,amsmath,amssymb,amsthm,mathtools}
\usepackage[textwidth=145mm,textheight=225mm,centering]{geometry}
\usepackage{microtype,booktabs,enumitem}
\usepackage[authoryear,round]{natbib}
\usepackage{xurl,xcolor}
\usepackage[colorlinks=true,allcolors=blue!50!black]{hyperref}
\newcommand{\workbenchurl}{https://github.com/KokunoYumeto/schemes-and-moduli-workbench}
\newcommand{\recordurl}{https://github.com/KokunoYumeto/mathematics-workbenches}
\newcommand{\OO}{\mathcal O}
\newcommand{\Fp}{\mathbf F_p}
\DeclareMathOperator{\Spec}{Spec}
\DeclareMathOperator{\Hom}{Hom}
\DeclareMathOperator{\QCoh}{QCoh}
\DeclareMathOperator{\Crys}{Crys}
\DeclareMathOperator{\Strat}{Strat}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{maintheorem}{Theorem}
\renewcommand{\themaintheorem}{\Alph{maintheorem}}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}\newtheorem{definition}[theorem]{Definition}
\theoremstyle{remark}\newtheorem{remark}[theorem]{Remark}
\numberwithin{equation}{section}
\emergencystretch=2em
\title{Grothendieck's comparison of infinitesimal crystals\ and stratifications, after Jiang}
\author{}
\date{30 November 2026}
\begin{document}
\maketitle
\begin{abstract}
Grothendieck proposed extending the comparison of infinitesimal crystals with stratified modules from smooth morphisms to flat morphisms of finite presentation, with a proviso on Noetherian bases and coherent coefficients. We prove this qualified assertion in every characteristic, using Jiang's derived comparison and a passage to ordinary coherent modules. We also prove the comparison for arbitrary flat coefficients over a Noetherian base. Explicit finite free families show why these hypotheses matter: over a non-Noetherian base an automorphism of the structure crystal can be invisible on the scheme, and over a regular Noetherian base a nonzero morphism with noncoherent target can be invisible. In positive characteristic we give an arbitrary-base description by relative Frobenius-divided modules, including the pure-Frobenius criterion, and a direct proof of the established cuspidal comparison. The mathematics and text are AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode, with separate same-model reconstruction and proof review on 30 November 2026; no human has checked them.
\end{abstract}

\section{Grothendieck's question and the comparison theorems}

This paper belongs to the series \emph{Cohomology and motives, II: crystals, the de Rham complex and descent}. An infinitesimal crystal specifies a module on every nilpotent thickening, compatibly with pullback. A stratification records transport between infinitesimally close points of the scheme itself. Smoothness allows the needed maps to lift locally, so in that case stratifications determine crystals. For a singular flat scheme such lifts can fail; recovering the crystal is a descent problem.

In \S1.8 of his notes on crystals, Grothendieck proposes the comparison for a flat morphism locally of finite presentation, qualifying the assertion by a locally Noetherian base and coherent coefficients. The definition and the surrounding discussion are in cote~6, scans~6--7; the qualified assertion is on manuscript page~5, scan~7 \citep{GrothendieckNotes}. He also observes the possible failure of faithfulness in the surrounding discussion. Theorem~\ref{thm:coherent} proves the qualified assertion. Theorems~\ref{thm:counterexample} and~\ref{cor:noetherian-counterexample} give finite free families explaining its boundary; they do not contradict his qualified sentence.

\begin{definition}\label{def:ordinary-crystals-stratifications}
The ordinary infinitesimal site $(X/S)_{\mathrm{inf}}$ has tests $U\hookrightarrow T$ over $S$, where $U$ is open in $X$ and the closed immersion is defined by a nilpotent ideal. A quasi-coherent crystal $\mathcal E$ assigns a quasi-coherent $\OO_T$-module $\mathcal E_T$ to each test, with compatible isomorphisms $h^*\mathcal E_{T'}\simeq\mathcal E_T$ for morphisms of tests. Pullback means ordinary tensor product. On the big site $U$ may be any $X$-scheme. We use the Zariski topology and allow arbitrary classical test schemes.

An ordinary stratification on $M\in\QCoh(X)$ is a compatible system of isomorphisms between its two pullbacks to all finite infinitesimal neighborhoods of the diagonal in $X\times_SX$. It is the identity on the diagonal and satisfies the cocycle on triple neighborhoods. These definitions are local on $X$ and $S$, and apply without a separatedness hypothesis. The diagonal crystal transitions define
\[
 \mathrm{res}:\Crys(X/S)\longrightarrow\Strat(X/S).
\]
Neither category uses divided powers.
\end{definition}

\begin{maintheorem}[Coherent coefficients]\label{thm:coherent}
Let $S$ be locally Noetherian and let $X\to S$ be flat and locally of finite presentation. Restriction is an equivalence between quasi-coherent infinitesimal crystals with coherent value on $X$ and ordinary coherent stratified $\OO_X$-modules over $S$.

Both categories use ordinary tensor pullback. The assertion holds on the small and big sites, with arbitrary classical tests. Values on Noetherian tests are coherent, and values on arbitrary tests are of finite presentation. There is no flatness assumption on the coefficient module and no restriction on the characteristic.
\end{maintheorem}

Thus a singular flat family over a Noetherian base still has the expected coherent comparison. For example, a coherent module on the base gives a constant-base crystal even when it has torsion; coefficient flatness is not implicit in this theorem.

\begin{maintheorem}[Flat coefficients of arbitrary rank]\label{thm:flat}
Let $S$ be locally Noetherian and let $X\to S$ be flat and locally of finite presentation. Restriction is an equivalence between quasi-coherent crystals whose values on every test are flat modules and ordinary stratified quasi-coherent $\OO_X$-modules flat over $\OO_X$.

There is no finite-generation hypothesis and no restriction on the characteristic. The equivalence restricts to finite locally free coefficients and holds on the small and big sites with arbitrary classical tests.
\end{maintheorem}

The next two statements distinguish the roles of base and coefficient finiteness. A morphism of stratifications is a morphism of the underlying modules satisfying compatibility; its vanishing is detected on $X$.

\begin{maintheorem}[Failure over a non-Noetherian base]\label{thm:counterexample}
For every prime $p$ there is a non-Noetherian $\Fp$-algebra $R$ and a finite free morphism $X\to\Spec R$ of rank $p$, with complete-intersection fibers, for which restriction from quasi-coherent infinitesimal crystals to ordinary stratifications is not faithful. The failure occurs among automorphisms of the rank-one structure crystal, on either infinitesimal site.
\end{maintheorem}

\begin{maintheorem}[Failure for noncoherent coefficients over a regular base]\label{cor:noetherian-counterexample}
For every prime $p$, put $R=\Fp[t]$ and
\[
 X=\Spec R[x]/(x^p-tx),\qquad V=R[t^{-1}]/R.
\]
The morphism $X\to\Spec R$ is finite free of rank $p$ with complete-intersection fibers. The constant-base crystal $\mathcal N_T=\OO_T\otimes_R V$ receives a nonzero morphism from the structure crystal whose restriction to $X$ is zero. The module $\mathcal N_X$ is neither finitely generated nor flat. Thus restriction can fail to be faithful over a regular Noetherian base when arbitrary quasi-coherent coefficients are allowed.
\end{maintheorem}

\subsection{Established results and the ordinary coefficient passage}

Grothendieck's published account distinguishes the infinitesimal and stratifying sites and proves their agreement in the formally smooth setting \citep[\S4.2, pp.~332--333]{Grothendieck1968}. Tonini and Zhang give an earlier nonfaithfulness example over an imperfect field, using its perfect closure, in a setting without the finite-presentation hypothesis here \citep[Example~6.16]{ToniniZhang}. Accordingly the existence of nonfaithfulness is not a new phenomenon; the finite free families in Theorems~\ref{thm:counterexample} and~\ref{cor:noetherian-counterexample} locate it within the geometric scope of Grothendieck's question.

The main comparison input is Jiang's derived theorem for a separated finite-type morphism of finite Tor-amplitude over a Noetherian base \citep[Theorem~2.1, Remark~2.4, Proposition~6.2, Theorem~6.3 and Appendix~B, Theorem~B.5]{Jiang}. Flatness ensures these hypotheses locally. A derived equivalence alone does not identify ordinary coefficient categories. For coherent modules we prove that the stratification lifts to the completed derived nerve and that taking $H^0$ produces a crystal; an ordinary completed \v{C}ech argument proves full faithfulness. A second proof uses a completed graph to show that the ambient derived enhancement restricts to a discrete module on $X$. For flat modules a nilpotent filtration proves that every derived test value is already an ordinary flat module.

The derived-operator context has continued to develop. Yang constructs a differential graded algebra describing the derived category over complex affine varieties and recovers the ordinary differential-operator algebra in the cuspidal case \citep[Theorem~1.1 and the following discussion, p.~2]{Yang}. Jeffries, Mallory, Miller, Pollitz and Quinlan-Gallego construct differential graded models for essentially finite-type algebras over a commutative Noetherian base; over a perfect field of characteristic $p$, their Frobenius formula applies to reduced essentially finite-type algebras \citep[Theorems~A--B, pp.~2--3]{JeffriesEtAl}. Those derived results provide context for the ordinary coefficient arguments here.

In positive characteristic, Theorem~\ref{thm:frobenius} describes arbitrary quasi-coherent crystals by relative Frobenius-divided modules over an arbitrary base. Under pure relative Frobenius, effective descent for modules gives the ordinary comparison. The descent theorem is due to Joyal--Tierney, with a published proof by \citet[Theorem~4, p.~41]{Mesablishvili}; see also \citet[Tag~08XA]{StacksProject}. Tonini--Zhang treat the Frobenius-divided comparison in their field setting \citep[\S6.2, Proposition~6.21 and Corollary~6.25]{ToniniZhang}. We spell out the arbitrary-base construction and its inverse on all classical tests.

The cuspidal conclusion of Proposition~\ref{cor:cusps} belongs to Ben-Zvi--Nevins's theory of cusps and differential operators: their ordinary left-module comparison is in Theorems~3.11 and~4.3, with ordinary pullback specified in Remark~4.5 \citep[pp.~11--16]{BenZviNevins}. Their separate right-module statement uses $!$-crystals. Our direct positive-characteristic proof uses a finite faithfully flat reverse Frobenius factor and ordinary descent. It also makes clear why purity of Frobenius is sufficient but not necessary. Coherent local freeness over a field is the established theorem of \citet[Theorem~6.8(3)--(4)]{ToniniZhang}.

A recent AI-produced treatment of the archive, Hua's edition, proves the truncated divided-power algebra presentation and reports Lean verification of its universal property and normal form \citep[Version~3, Part~17, section on cote~5]{Hua}. That is divided-power algebra. The present paper concerns ordinary nilpotent thickenings; no Lean verification of the comparison theorems is claimed. We make no priority claim for consequences of the cited work.

\section*{Proof overview}

The difficulty in Theorem~\ref{thm:coherent} is that derived pullback of a nonflat module can have negative cohomology. Flatness of $X/S$ makes each completed diagonal ring flat over its chosen factor. A coherent stratification therefore gives a derived object on the formal nerve. Jiang's comparison extends it to a derived crystal. On a nilpotent test, a finite filtration by powers of the test ideal proves that this object has no positive cohomology; taking degree zero then commutes with ordinary pullback. The same filtration applied to every module proves the stronger flatness assertion in Theorem~\ref{thm:flat}.

Full faithfulness has a direct ordinary proof. The completed graph nerve of a test becomes split after reduction by its nilpotent ideal. A finite filtration makes its augmented complex exact before reduction, so a compatible map descends uniquely. In the alternative proof, the two projections from an ambient completed graph force the derived restriction of a coherent ambient module to $X$ to be discrete. Noetherianity enters through exact completion and finite-module algebra, and flatness of the family enters through the vertex and graph maps.

The counterexamples use principal parts of unbounded order. A recurrence produces sections compatible at every Frobenius level, vanishing on $X$ but surviving on one square-zero thickening. The proof constructs these sections on every test directly. Separately, affine-space Frobenius gives a finite faithfully flat nilpotent thickening at each level, yielding the arbitrary-base Frobenius description. For cusps, a reverse Frobenius factor becomes flat by Cohen--Macaulayness and miracle flatness. These positive-characteristic arguments do not require coefficient finiteness.

'''

body = old[old.index(r'\section{Completed descent'):old.index(r'\section*{Note on method and reuse}')]

# Replace the one-sided faithfulness proof with the independently reconstructed
# completed version.  The retained Cech lemma supplies faithful flatness.
start = body.index(r'\begin{proof}', body.index(r'\begin{proposition}\label{prop:faithfulness}'))
end = body.index(r'\end{proof}', start) + len(r'\end{proof}')
body = body[:start] + r'''\begin{proof}
Let $u:\mathcal E\to\mathcal F$ have $u_X=0$. Work over affine opens $S=\Spec R$ and $V=\Spec A\subset X$. First let $U=\Spec C\hookrightarrow T=\Spec B$ be a Noetherian test with $U\to V$, and write $I=\ker(B\to C)$. The crystal property gives
\[
 \mathcal F_T/I\mathcal F_T=C\otimes_A\mathcal F_V.
\]
This is finite over $C$. Lift generators and iterate $I^N=0$ to see that $F_T=\Gamma(T,\mathcal F_T)$ is finite over $B$; finiteness need not be assumed before this nilpotent Nakayama argument.

Put $D=B\otimes_R A$, let $J$ be its graph ideal for $D\to C$, and put $P=\widehat D_J$. For every $n$, the test $U\hookrightarrow\Spec(D/J^n)$ maps to both $T$ and $V$. Its pullback of $u$ is zero because $u_V=0$. Consequently the image of
\[
 P\otimes_Bu_T:P\otimes_BE_T\longrightarrow P\otimes_BF_T
\]
vanishes modulo $J^n$ for every $n$. The target is the completion of the finite $D$-module $D\otimes_BF_T$, hence is separated and complete \citep[Tag~00MA]{StacksProject}. The displayed map is therefore zero. Lemma~\ref{lem:cech} shows that $B\to P$ is faithfully flat: it is flat and $N\to P\otimes_BN$ is injective for every $N$. Thus $u_T=0$. No finiteness of $E_T$ has been used.

For an arbitrary affine test, choose a presentation $A=R[z_1,\ldots,z_d]/K$, lift the images of $z_i$ to $B$, and choose $N$ with $I^N=0$. The map from the polynomial ring annihilates $K^N$, so the test maps to
\[
 V\hookrightarrow\Spec\bigl(R[z_1,\ldots,z_d]/K^N\bigr).
\]
This is a Noetherian finite-type test on which $u$ is zero. Crystal pullback gives $u_T=0$. The construction is valid for both sites and glues over the affine opens, proving the proposition.
\end{proof}''' + body[end:]

# Use named references rather than unnamed references to preceding statements.
body = body.replace('from the lemma.', r'from Lemma~\ref{lem:cech}.')
body = body.replace('flat as above', r'flat by Lemma~\ref{lem:cech}')

alternative = r'''
\subsection{An alternative proof through the completed graph}

The ordinary \v{C}ech proof also has a derived counterpart. The following calculation explains precisely why an ordinary coherent crystal has a derived enhancement whose restriction to $X$ is a module.

\begin{lemma}[The completed graph calculation]\label{lem:graph-tor}
Let $R$ be Noetherian, let $P=R[t_1,\ldots,t_d]$, and let $A=P/I$ be flat over $R$. Put $Q=\widehat P_I$, and let $C$ be the completion of $P\otimes_RP$ along the diagonal copy of $\Spec A$. Suppose $N$ is a finite $Q$-module with an isomorphism
\[
 C\otimes_{Q,p_1}N\simeq C\otimes_{Q,p_2}N.
\]
Then $A\otimes_Q^{\mathbf L}N$ is concentrated in degree zero, where its value is $N/IN$.
\end{lemma}
\begin{proof}
First consider a flat finite-type map $P_0\to B_0$ of Noetherian rings, with ideals $I_0\subset P_0$ and $J_0\subset B_0$ satisfying $I_0B_0\subset J_0$. Set $Q_0=\widehat{P_0}_{I_0}$. The ring $Q_0\otimes_{P_0}B_0$ is Noetherian and flat over $Q_0$, and
\[
 (Q_0\otimes_{P_0}B_0)/J_0^n
 =Q_0\otimes_{P_0}(B_0/J_0^n)=B_0/J_0^n.
\]
The last identity follows because $I_0^n$ annihilates $B_0/J_0^n$. Completing and using flatness of Noetherian completion \citep[Tag~00MB]{StacksProject} shows that $\widehat{B_0}_{J_0}$ is flat over $Q_0$. This argument does not require the two original ideals to define an adic morphism.

Writing $z_i=t_i^{(2)}-t_i^{(1)}$ identifies $C$ with $Q[[z_1,\ldots,z_d]]$, so both vertex maps $Q\to C$ are flat. Put
\[
 D=C/I_{p_1}C=A[[z_1,\ldots,z_d]].
\]
Through $p_1$, this ring is faithfully flat over $A$. Through $p_2$, it is the graph completion of $A\otimes_RP$. The map $P\to A\otimes_RP$ is flat because $A/R$ is flat. Applying the preceding completion calculation proves that $Q\to D$ through $p_2$ is flat.

The given isomorphism can be read with derived tensor products because the vertex maps to $C$ are flat. Tensoring it derivedly with $D$ gives
\[
 D\otimes_A^{\mathbf L}(A\otimes_Q^{\mathbf L}N)
 \simeq D\otimes_{Q,p_2}^{\mathbf L}N.
\]
The right side is a module in degree zero. Faithful flatness of $A\to D$ makes all negative cohomology on the left vanish before this base change. There is no positive cohomology because $N$ is a module. Its degree-zero reduction is $N/IN$, as asserted.
\end{proof}

Here is the resulting alternative proof of full faithfulness in Theorem~\ref{thm:coherent}. Choose locally a polynomial presentation $X=\Spec A\hookrightarrow\Spec P$. For an ordinary coherent crystal $\mathcal E$, its values $N_n$ on $\Spec(P/I^n)$ are finite compatible modules. Their inverse limit is a finite $Q$-module $N$ with $N/I^nN=N_n$; this is the complete-module effectivity theorem \citep[Tags~031D and~09B8]{StacksProject}. On the completed ambient nerve, crystal transitions give compatible isomorphisms between the vertex pullbacks of $N$. These are derived descent data because every ambient vertex ring is a power-series ring over $Q$, hence flat over it. Coherence and the finite-module completion theorem identify the ordinary finite-neighborhood data with these complete modules. Ordinary complete modules are derived complete \citep[Tag~091T]{StacksProject}; the formal-spectrum interpretation is \citet[Tag~0H0L]{StacksProject}.

The ambient formal nerve covers the infinitesimal prestack: on an affine nilpotent test, the finitely many polynomial coordinates lift, and a power of $I$ vanishes on those lifts. Jiang's comparison, in the ambient form used in the proof of his Theorem~6.3, therefore gives a derived crystal $K_{\mathcal E}$. Its derived restriction to $X$ is $A\otimes_Q^{\mathbf L}N$. Lemma~\ref{lem:graph-tor} proves that this restriction is the ordinary module $\mathcal E_X$.

On a test admitting a lift to $\Spec(P/I^n)$, the value of $K_{\mathcal E}$ is the derived pullback of $N$. Its zeroth cohomology is the ordinary pullback of $N_n$, and hence equals the original value $\mathcal E_T$. Such lifts exist locally on every test, and the ambient descent identifications make the equality compatible on overlaps. Thus $H^0(K_{\mathcal E})=\mathcal E$, including on morphisms. The intrinsic stratification of $K_{\mathcal E}$ is the derived enhancement of the ordinary stratification of $\mathcal E_X$ constructed in the proof of Theorem~\ref{thm:coherent}.

A stratified morphism on $X$ consequently extends uniquely to a derived morphism by Jiang's equivalence, and taking $H^0$ extends it to an ordinary crystal morphism. Conversely every ordinary crystal morphism induces the ambient derived morphism just constructed, so uniqueness follows from the same equivalence. This gives full faithfulness again. The completed graph calculation is what permits this argument for nonflat coherent coefficients.

'''
pos = body.index(r'\begin{proof}[Proof of Theorem~\ref{thm:flat}]')
body = body[:pos] + alternative + body[pos:]

# The exact field result is known; cite it instead of reproducing its proof.
start = body.index(r'\begin{proof}', body.index(r'\begin{corollary}\label{cor:field}'))
end = body.index(r'\end{proof}', start) + len(r'\end{proof}')
body = body[:start] + r'''\begin{proof}
Tonini--Zhang's Theorem~6.8(3) makes coherent stratified coefficients locally free in this setting: the faithfully flat cover obtained by extending the ground field to its perfect closure satisfies their adic-separation hypothesis. Their Theorem~6.8(4) gives local freeness for coherent infinitesimal crystals on locally finite-type schemes over any field \citep[pp.~22--25]{ToniniZhang}. Theorem~\ref{thm:coherent}, or equivalently the finite locally free part of Theorem~\ref{thm:flat}, then gives the comparison. These are consequences of the cited field theorem, not additional claims of novelty.
\end{proof}''' + body[end:]

# State the supporting Frobenius theorem in its proof section.
frob = r'''A ring map $A\to B$ is \emph{pure} if $L\to B\otimes_A L$ is injective for every $A$-module $L$. For a morphism of schemes this is understood locally on affine opens.

\begin{theorem}[Relative Frobenius and arbitrary coefficients]\label{thm:frobenius}
Let $S$ be any scheme of characteristic $p$ and let $X\to S$ be locally of finite presentation. Put $X^{(n)}=X\times_{S,F_S^n}S$. Quasi-coherent crystals on either ordinary infinitesimal site are equivalent to systems
\[
 M_n\in\QCoh(X^{(n)}),\qquad
 F_{X^{(n)}/S}^*M_{n+1}\simeq M_n
\]
of arbitrary quasi-coherent modules. If every relative Frobenius $F_{X^{(n)}/S}$ is pure, restriction also identifies these categories with ordinary stratified quasi-coherent $\OO_X$-modules. No perfectness, reducedness, flatness or Noetherian hypothesis on $S$ or $X/S$ is imposed beyond the stated local finite presentation.
\end{theorem}

'''
pos = body.index(r'\begin{proof}[Proof of Theorem~\ref{thm:frobenius}]')
body = body[:pos] + frob + body[pos:]
body = body.replace(r'Locally on $X$ and $R$, choose', r'Write $R$ for the base in this local construction. Locally on $X$ and $R$, choose')
body = body.replace(r"More generally the same statement for smooth $Y/R$ is \cite[Lemma~50.19.5, Tag~0FW2]{StacksProject}.", '')
body = body.replace(r'It is finite faithfully flat over $T$ and is a nilpotent thickening of $U$.  For the latter assertion, modulo $J$ the extra difference ideal is finitely generated and killed elementwise by the $p^n$th power; adding $J$ preserves nilpotence.', r'''The map $Z\to T$ is finite faithfully flat. Give $Z$ the \emph{diagonal} closed immersion $U\hookrightarrow Z$ determined by $U\hookrightarrow T$ and its prescribed map $U\to X\hookrightarrow Y_n$. This is a nilpotent immersion: locally its ideal is generated by $J$ and the differences between the finitely many ambient coordinates and chosen lifts in $T$. Modulo $J$ these differences have $p^n$th power zero, because the fiber product is over $X^{(n)}$. An ideal with $d$ such generators has power $d(p^n-1)+1$ equal to zero; adding the nilpotent ideal $J$ preserves nilpotence. The two resulting maps of infinitesimal tests agree over $X$, because their common underlying map is the specified map from $U$.''')
body = body.replace(r'\cite[Theorem~35.4.22, Tag~08WE]{StacksProject}', r'\cite[Tag~08XA]{StacksProject}')

# Strengthen the explicit boundary checks already implicit in the formula.
needle = r'We regard $t$ as $(t,0)$ and $I$ as the ideal $0\oplus I$ of $R$.'
body = body.replace(needle, needle + r''' The ring $R$ is not Noetherian: finitely many elements of $I$ have bounded pole order in $t$, and multiplication by $R_0$ cannot increase that order. As $I^2=0$, the ideal $I$ cannot be finitely generated over $R$.''')
body = body.replace(r'\begin{proof}[Proof of Corollary~\ref{cor:noetherian-counterexample}]', r'\begin{proof}[Proof of Theorem~\ref{cor:noetherian-counterexample}]')
body = body.replace('Thus this example does not fall under the coherent-coefficient hypothesis.', r'''Moreover $1\otimes[t^{-1}]$ is nonzero in $A\otimes_RI$ and is killed by $t$, while multiplication by $t$ is injective on $A$. The module is therefore not flat over $A$. This verifies both coefficient qualifications in the theorem.''')

# The power-factor theorem is a known input.  Keep only its application.
start = body.index('We first prove that $B^{p^N}')
end = body.index('The power map gives', start)
body = body[:start] + r'''The power property for finite universal homeomorphisms says that every element of $B$ has a sufficiently high $p$-power in $A$ \citep[Tag~0CNF]{StacksProject}; Koll\'ar's Proposition~6.6 gives the corresponding relative Frobenius factorization \citep{Kollar}. Since $B$ has finitely many algebra generators over $A$, one exponent $N$ works for all of $B$.

''' + body[end:]
body = body.replace('On a finite affine cover the preceding power argument gives', r'Applying the power factorization in Lemma~\ref{lem:homeomorphism} on a finite affine cover gives')
body = body.replace(r"On the smooth scheme $Y^{(N)}$, relative Frobenius is finite locally free and surjective, as seen from an \'etale coordinate chart and the monomial basis on affine space. Its purity and Theorem~\ref{thm:frobenius} give the crystal--stratification comparison there.", r"On the smooth scheme $Y^{(N)}$, the ordinary comparison is Grothendieck's formally smooth comparison \citep[\S4.2, pp.~332--333]{Grothendieck1968}.")
cusps = r'''\begin{proposition}[The cuspidal comparison]\label{cor:cusps}
Let $k$ be a perfect field of characteristic $p$, and let $X$ be an integral Cohen--Macaulay $k$-variety admitting a finite universal homeomorphism $f:Y\to X$ with $Y$ smooth. Restriction is an equivalence between quasi-coherent infinitesimal crystals and ordinary stratified quasi-coherent $\OO_X$-modules, with arbitrary coefficients. In particular the comparison holds for $\Spec k[t^2,t^3]$, although its Frobenius is not pure for any prime $p$.
\end{proposition}

'''
pos = body.index(r'\begin{lemma}\label{lem:homeomorphism}')
body = body[:pos] + cusps + body[pos:]

method = r'''\section*{Note on method and reuse}

The mathematics and text are AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode, on 30 November 2026. The main statements received a separate same-model reconstruction from their statements before the inherited proofs were opened by that reader, followed by a source-exposed comparison of the complete arguments. The reconstruction's Frobenius inverse omitted an identification of the two maps to $X$; the diagonal test in the proof of Theorem~\ref{thm:frobenius} makes that identification explicit. The frozen reconstruction and the subsequent correction are distinguished in the verification records. The counterexamples also have the direct all-test proofs printed here. Every proof and relied-on primary input was read at its stated scope. The finite arithmetic was rerun by both methods described in Section~5; it does not certify an infinite family by enumeration. These checks are by the same model. No human has checked the mathematics, and no formal verification of these comparison theorems is claimed. The text and original computations are dedicated to the public domain under CC0~1.0. Programs and verification records are available through \url{\workbenchurl}; the permanent record address is \url{\recordurl}.

'''
bib = old[old.index(r'\begin{thebibliography}'):]
bib = bib.replace(r'cote~6, \S1.8, archive sheet~6 (PDF image~7).', r'cote~6, \S1.8, scans~6--7, especially manuscript page~5, scan~7.')
bib = bib.replace(r'(Version~2)', r'(Version~3)').replace('2611.00125v2','2611.00125v3')
bib = bib.replace('Tags 00IP, 00IQ, 00HR, 00MA, 00MB, 00R4, 08WE, 0CNF, and 0FW2.', 'Tags 00MA, 00MB, 00R4, 031D, 09B8, 091T, 08XA, 023T, 0CNF, and 0H0L.')
pos = bib.index(r'\bibitem[Mesablishvili')
bib = bib[:pos] + r'''\bibitem[Koll\'ar(1997)]{Kollar}
Koll\'ar, J. (1997). Quotient spaces modulo algebraic groups. \emph{Annals of Mathematics, 145}(1), 33--79. Proposition~6.6; original source at \url{https://arxiv.org/abs/alg-geom/9503007v1}.
''' + bib[pos:]

tex = front + body + method + bib
labels = set(re.findall(r'\\label\{([^}]+)\}', tex))
mapping = {}
for label in labels:
    if ':' in label:
        typ, name = label.split(':', 1)
        # These two inherited names are now theorem/proposition labels.
        if label == 'cor:noetherian-counterexample': typ='thm'
        if label == 'cor:cusps': typ='prop'
        mapping[label] = typ + '-oc-' + name
for old_label,new_label in sorted(mapping.items(),key=lambda x:-len(x[0])):
    tex=tex.replace('{'+old_label+'}','{'+new_label+'}')
out=W/'papers/08_ordinary_crystals/VOL_III_B_CRYSTALS_08_ordinary_crystals.tex'
out.write_text(tex)
print(out)
print('Label map:', mapping)
