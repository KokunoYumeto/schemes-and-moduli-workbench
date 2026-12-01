"""Finish the checked weak-Lefschetz manuscript; no QA approval is asserted here.
Inputs are our attached draft and our opened public note; third-party texts are cited.
"""
from pathlib import Path
import re,json
W=Path(__file__).resolve().parents[1]; B=W.parent/'VOL_III_B_CRYSTALS_base'
src=B/'returns/POLISH_CRISTAUX/POLISH_CRISTAUX_checkpoint_50/workbench/papers/paper1/main.tex'
s=src.read_text()
P=W/'papers/06_weak_lefschetz';P.mkdir(parents=True,exist_ok=True)
def sub(a,b):
 global s
 assert a in s,a[:100]
 s=s.replace(a,b)
s=s.replace('\\date{24 November 2026}','\\date{30 November 2026}')
s=s.replace('\\emergencystretch=1em','\\emergencystretch=2em')
s=s.replace('\\newtheorem{theorem}{Theorem}[section]',r'''\newtheorem{theorem}{Theorem}[section]
\newtheorem{maintheorem}{Theorem}
\renewcommand{\themaintheorem}{\Alph{maintheorem}}
\newcommand{\Pic}{\operatorname{Pic}}
\newcommand{\Hom}{\operatorname{Hom}}''')
s=s.replace(r'\newcommand{\recordurl}{https://github.com/KokunoYumeto/mathematics-workbenches}',r'\newcommand{\recordurl}{https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0003.md}')
for lab in ['thm:main','thm:all-primes','thm:intro-injectivity']:
 pat=r'\\begin\{theorem\}(\[[^\]]*\])?\\label\{'+re.escape(lab)+r'\}([\s\S]*?)\\end\{theorem\}'
 s,n=re.subn(pat,lambda m:'\\begin{maintheorem}'+(m[1] or '')+'\\label{'+lab+'}'+m[2]+'\\end{maintheorem}',s,count=1);assert n==1
sub('The mathematics and text were produced and checked by GPT-6 Astra Pro, including separate statement-only reconstructions of the main theorems by the same model; no human has verified them.',r'The mathematics and text are AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode, and were checked on 30 November 2026, including separate same-model reconstructions of the main statements; no human has checked the mathematics.')
sub('The purpose of this paper is to distinguish',r'This paper belongs to the series \emph{Cohomology and motives, II: crystals, the de Rham complex and descent}. Its purpose is to distinguish')
a=s.index("In \\emph{Torsion en cohomologie cristalline}, cote 4")
b=s.index('\n\nHere is the complete construction',a)
s=s[:a]+r'''In \emph{Torsion en cohomologie cristalline}, cote 4 of the Montpellier archive, Grothendieck admits that restriction to a smooth hyperplane section should have torsion-free cokernel and identify the full torsion subgroups in degree $n-1$. His equation (8.3.3) also asserts injectivity. The torsion assertion is in \S8.3 on archive page 3, scan 4; the injectivity assertion is on archive page 4, scan 5. In \S8.1 on archive page 2, scan 3, the qualification requiring sufficiently large degree is deleted \citep[\S\S8.1,8.3, cote 4, scans 3--5]{Grothendieck}. The examples below refute the unrestricted torsion and injectivity assertions. They address an assertion admitted in a manuscript; Grothendieck does not give a proof there.''' +s[b:]

sub('Increasing the degree to two repairs both torsion assertions for this fixed embedding.',r'Increasing the degree to two repairs both torsion assertions for this fixed embedding. For a smooth curve in $|A|$, the tangent kernel of restriction on Picard schemes has dimension one, so that restriction is not a closed immersion; Corollary~\ref{cor:picard} records the all-characteristic statement.')
sub('Raynaud constructed smooth polarized surfaces violating Kodaira vanishing \\citep{Raynaud}; Mukai extended',r'Raynaud constructed smooth polarized surfaces violating Kodaira vanishing; the construction is reviewed and extended by \citet[pp.~1--2 and \S2]{Mukai}. Mukai developed')
# Replace the unrelated weights paragraph with the precisely compared public predecessor and neighboring work.
a=s.index('A recent neighboring account writes out Alpöge')
b=s.index('\n\\section*{Proof overview}',a)
s=s[:a]+r'''Lauritzen proved very ampleness for ample line bundles on the projective homogeneous spaces considered in his \S4.2, giving earlier very ample Kodaira counterexamples \citep[Introduction and \S4.2]{Lauritzen}. Lauritzen and Rao gave explicit examples of dimension $3n-3$, $n\ge3$, with nonvanishing in degree $3n-4$ \citep[Introduction and \S2]{LauritzenRao}. These results do not give the surface first-cohomology example used here. Bhatt's proof of Proposition 7.2 uses roots of a basis to obtain global generation after a finite cover \citep[p.~1771]{Bhatt}; Mukai observes preservation of nonvanishing under a cover of degree prime to the characteristic \citep[p.~2]{Mukai}. Lemma~\ref{lem:roots} proves very ampleness for the full simultaneous cover by retaining both the root sections and the pulled-back sections.

The surface construction, its all-characteristic version, and this root-cover observation appeared in the AI-produced note \emph{Very ample counterexamples to Kodaira vanishing on surfaces in every characteristic, answering a question of Raynaud}, hexagon:2611.00936v3 \citep{PublicSurface}. Their proofs and the surface's Picard consequence are included here. The additional conclusions are the integral crystalline counterexamples, the two exact degree thresholds, and the integral lattice analysis behind them. The sufficiently ample theorem is classical: the explicit regularity expression in Theorem~\ref{thm:regularity} is a short form of the argument in \citet[Lemma 2.12]{BMS}.

A recent application by Bernasconi and Valloni uses failure of Kodaira vanishing to study Brauer--Manin sets. They construct Raynaud surfaces for which the $p$th power of the nonvanishing bundle is globally generated and separates points \citep[Theorem 1.2 and Propositions 3.13--3.14]{BV}. That separation statement concerns the $p$th power and allows purely inseparable maps on fibres. Our surface construction makes the nonvanishing bundle itself very ample. No arithmetic conclusion about a Brauer--Manin set is asserted here.

\paragraph{Outline of Theorem~\ref{thm:main}.}
The explicit curve supplies a generated polarization with one exceptional negative power. A tame root cover makes it very ample and preserves the exception. On the product with $\PP^1$, universal coefficients turn the resulting coherent cohomology growth into crystalline torsion. The relative de Rham differential proves saturation for every degree at least two.

\paragraph{Outline of Theorem~\ref{thm:all-primes}.}
The degree-$(p+1)$ cyclic cover gives the same generated endpoint of the classical nonvanishing range. A uniform bound on one-forms then chooses the projective-line factor large enough to force strict torsion growth.

\paragraph{Outline of Theorem~\ref{thm:intro-injectivity}.}
Two Tango iterations give negative first-cohomology dimensions $360,1,0$, and the simultaneous cover changes the first value to $1203$ while leaving the first Betti number $842$. The conjugate edge therefore forces a crystalline kernel in degree one. The integral first lattice, or alternatively tame characters, treats degree two. A line subbundle of one-forms and the conormal sequence prove injectivity in every higher degree.
''' + s[b:]
# Keep the independently reconstructed existence statement distinct from the numerically fixed model.
sub(r'In characteristic two, let $(U,H)$ be the smooth threefold and very ample line bundle constructed in Definition~\ref{def:threefold}: two Tango iterations of degrees 21 and 5 start from $y^2+y=x^{843}$, and 843 simultaneous 445th roots make the polarization very ample. For every smooth $Y_d\in|H^d|$,',r'Over every algebraically closed field of characteristic two there exist a smooth projective connected threefold $U$ and a very ample line bundle $H$ such that, for every smooth $Y_d\in|H^d|$,')
sub('Thus integral weak Lefschetz can fail by a kernel as well as by a nonsaturated image.',r'An explicit choice of $(U,H)$ is given in Definition~\ref{def:threefold}: two Tango iterations of degrees 21 and 5 start from $y^2+y=x^{843}$, and 843 simultaneous 445th roots make the polarization very ample. Thus integral weak Lefschetz can fail by a kernel as well as by a nonsaturated image.')

# Include the public irregularity statements and calculation in their natural places.
sub(r'\quad h^0(S,L)=6,\quad h^0(S,L^9)=556.',r'\quad h^0(S,L)=6,\quad h^0(S,L^9)=556,\quad h^1(S,\OO_S)=9.')
sub('These are finite exact dimensions, not numerical approximations.',r'''Finally the three summands of $\psi_*\OO_S$ are $\OO_P$, $\OO_P(-1)\otimes\pi^*N^2$, and $\OO_P(-2)\otimes\pi^*N^4$. Their direct images are $\OO_C,0,0$, and their first higher direct images are $0,0,N$, by \eqref{eq:duality}. Leray on the curve gives $h^1(S,\OO_S)=g(C)+h^0(C,N)=7+2=9$.''')
# Restore the complete positive-dimensional, all-characteristic root-cover theorem.
a=s.index(r'\begin{lemma}[Very ampleness by simultaneous roots]')
b=s.index(r'\begin{proof}[Proof of Theorems',a)
s=s[:a]+r'''\begin{proposition}[Very ampleness by simultaneous roots]\label{lem:roots}
Let $S$ be a smooth projective connected variety of positive dimension over an algebraically closed field of characteristic $p\ge0$. Let $L$ be generated by its global sections, and suppose $L^q$ is very ample for an integer $q>1$ invertible in the field. Choose a general basis $b_1,\ldots,b_r$ of $H^0(S,L^q)$ and form the simultaneous root cover $\rho:X\to S$ with $z_i^q=b_i$, where $z_i$ is a section of $\rho^*L$. Then $X$ is smooth, projective, and connected, $\deg\rho=q^r$, and $A=\rho^*L$ is very ample. For every integer $d$ and every $j\ge0$,
\begin{equation}\label{eq:root-cohomology}
 H^j(X,A^{-d})=
 \bigoplus_{0\le a_1,\ldots,a_r<q}
 H^j\bigl(S,L^{-(d+a_1+\cdots+a_r)}\bigr).
\end{equation}
\end{proposition}
\begin{proof}
Successive applications of Bertini to $S$ and the smooth intersections already chosen make all branch intersections transverse and ensure that no $\dim S+1$ branch divisors meet \citep[Tag 0FD6]{Stacks}. These conditions and linear independence are nonempty open conditions on tuples of sections; their finite intersection is nonempty in the irreducible space of tuples. This justifies the choice of a basis.

The defining algebra is
\[
 \rho_*\OO_X=\bigotimes_{i=1}^{r}\left(\bigoplus_{a=0}^{q-1}L^{-a}\right),
\]
where multiplication crossing degree $q$ uses $b_i$. It is locally free of rank $q^r$. At a point of $S$, the equations of the branch divisors through it form part of a regular system of parameters. Adjoining their roots replaces these parameters by $q$th roots; the remaining root equations are \et ale because their right sides are units and $q$ is invertible. Hence $X$ is smooth. The pullback of the ample bundle $L$ is ample, so the finite cover is projective. As $S$ has positive dimension, $H^0(S,L^{-a})=0$ for $a>0$. The algebra decomposition therefore gives $H^0(X,\OO_X)=k$. Thus $X$ is connected, and smoothness then makes it integral.

Let $s_0,\ldots,s_v$ generate $L$. The sections $\rho^*s_j$ and $z_i$ define a map to projective space. On the chart $s_j\ne0$, the functions $b_i/s_j^q$ generate the coordinate ring of $S_{s_j}$, because $L^q$ embeds $S$. On the cover they equal $(z_i/s_j)^q$, and the ratios $z_i/s_j$ generate the remaining finite algebra. Thus the projective map is a closed immersion on these charts. They cover its image; properness makes the immersion globally closed. Its hyperplane bundle is $A$. The splitting of $\rho_*\OO_X$ and the projection formula give \eqref{eq:root-cohomology}.
\end{proof}

The positive-dimension hypothesis is necessary: on $\Spec k$ the equation $z^q=c\ne0$ gives $q$ points. Also, the pulled-back sections $s_j$ are needed in the embedding argument; the roots alone identify a tuple $(z_i)$ with $(\zeta z_i)$ for $\zeta\in\mu_q$.

''' +s[b:]
s=s.replace('are \\et ale','are \\mbox{\'etale}') # spelling is normalized again below
s=s.replace("are \\mbox{'etale}","are \\'etale")
s=s.replace(r'Use Proposition~\ref{prop:polarization} with $q=(p+1)^2$ and Lemma~\ref{lem:roots}.',r'Use Proposition~\ref{prop:polarization} with $q=(p+1)^2$ and Proposition~\ref{lem:roots}.')
s=s.replace(r'Lemma~\ref{lem:roots}',r'Proposition~\ref{lem:roots}')
sub('There are six sections of $L$ and 556 root sections, so the displayed immersion has target $\\PP^{561}$ and degree $9^{556}$ over $S$.',r'''The same decomposition gives
\[
 h^0(X,A)=h^0(S,L)+556h^0(S,\OO_S)=6+556=562,
\]
\[
 h^1(X,\OO_X)=h^1(S,\OO_S)+556h^1(S,L^{-1})=9+556=565.
\]
All other summands vanish by ampleness or Lemma~\ref{lem:dimensions}. Thus the six pullback sections and 556 root sections form the complete linear system, whose embedding has target $\PP^{561}$ and whose cover has degree $9^{556}$ over $S$.''')
sub('Every smooth divisor $Y_d\\in|A^d|$ is connected because it is ample.',r'Every smooth divisor $Y_d\in|A^d|$ is connected by the ample-divisor connectedness theorem \citep[Tag 0FD9]{Stacks}.')
insert=r'''\begin{corollary}[Picard restriction on the surface]\label{cor:picard}
For the surface $(X,A)$ of Theorem~\ref{thm:all-primes} and every smooth curve $D\in|A|$, restriction
\[
 \Pic^\tau_{X/k}\longrightarrow\Pic^\tau_{D/k}
\]
is not a closed immersion. Its kernel contains the image of a nonzero homomorphism $\alpha_p\to\Pic^\tau_{X/k}$, where $\alpha_p$ is the kernel of Frobenius on $\mathbb G_a$. In characteristic two, $h^0(X,A)=562$, $h^1(X,\OO_X)=565$, and the tangent space of the restriction kernel has dimension exactly one. These statements also apply to restriction of the full Picard schemes.
\end{corollary}
\begin{proof}
Connectedness and the divisor sequence identify the kernel on $H^1(\OO)$ with $H^1(X,A^{-1})$, which is nonzero by Theorem~\ref{thm:all-primes} and one-dimensional in characteristic two by Lemma~\ref{lem:dimensions} and \eqref{eq:root-cohomology}. These are the tangent spaces at the identity of the Picard schemes; a closed immersion induces an injection on them. The nonzero homomorphism from $\alpha_p$ follows from \citet[Theorem 7.6, p.~18 of arXiv v2]{Kweon}, whose hypotheses are precisely a smooth ample effective divisor on a smooth projective variety. Since $\Pic^\tau$ is an open subgroup containing the identity, the same tangent calculation applies to the full Picard schemes.
\end{proof}

This answers negatively the closed-embedding part of Kweon's Question 7.7 \citep[pp.~18--19 of arXiv v2]{Kweon}. It does not decide injectivity on geometric points. The surface and root-cover statements, including this consequence, are those of \citet{PublicSurface}.

'''
sub(r'\section{Differentials and the numerical constant}',insert+r'\section{Differentials and the numerical constant}')
sub('Derived crystalline base change gives the natural exact sequences',r'Derived crystalline base change and perfectness \citep[Corollary 7.9 and Theorem 7.24.2--3, pp.~7.15 and 7.32]{BerthelotOgus} give the natural exact sequences')
# A distinct, fully written proof for the degree-two negative conclusion.
alt=r'''\subsection{A second proof in degree two, using tame characters}

The integral lattice argument proves more than the degree-two failure. The following proof isolates the character that forces that failure.

\begin{proposition}[A character detecting the degree-two kernel]\label{prop:character-kernel}
For every smooth $Y\in|H^2|$ in Definition~\ref{def:threefold}, the coherent restriction kernel contains a class whose conjugate de Rham class is outside the image of $C^1(U)/2$. Consequently the kernel of $C^2(U)[2]\to C^2(Y)[2]$ is nonzero.
\end{proposition}
\begin{proof}
Write $\Gamma=(\mu_{445})^{843}$ for the group of $\rho:U\to R$, and let $\mu_5$ act on the second Tango cover $R\to\PP_S(V_2)$. Both Tango fibrations have rational cuspidal geometric fibres and sections. A map from such a fibre to an abelian variety is constant, because it pulls back to a constant map from its normalization $\PP^1$. Descent along the fibrations, or their pushforward equality for structure sheaves and the sections, identifies $\operatorname{Alb}(R)$ with $\operatorname{Jac}(C)$. Thus $C^1(R)$ has rank $842$ and the $\mu_5$-action on it is trivial \citep[II, Proposition 3.11 and Remark 3.11.2]{Illusie}.

The local root equations show
\[
 (\rho_*\Omega_U^\bullet)^\Gamma=\Omega_R^\bullet.
\]
Indeed, for a branch coordinate $x=w^{445}$, the invariant differential $w^{444}dw$ is $dx/445$; use this in each branch coordinate and \et ale descent in the others. Taking invariants is exact since the group order is odd. Hence $H^1_{\dR}(R)\to H^1_{\dR}(U)$ is injective. Universal coefficients then make $C^1(R)/2\to C^1(U)/2$ injective. Both free modules have rank $842$ by Proposition~\ref{prop:threefold-positive}, so Nakayama gives an integral isomorphism. The image of $C^1(U)/2$ is therefore $\Gamma$-invariant and comes from the $\mu_5$-invariant crystalline image on $R$. This assertion does not require an action of $\mu_5$ on the root cover.

Let $\delta$ generate $H^1(R,L^{-2})=k$. In \eqref{eq:threefold-negative} it is the $j=3$ term, so it has $\mu_5$-character $3$. Multiplication by $\delta$ gives an isomorphism
\[
 H^0(R,L)=H^0(S,B)\oplus H^0(S,B^5)
 \xrightarrow{\ \sim\ }H^1(R,L^{-1}).
\]
To check this map, the two section summands have cyclic indices $0,1$, and their products with the $j=3$ term are the $j=3,4$ summands of \eqref{eq:threefold-negative}. No index wraps modulo five. Relative duality identifies these products with multiplication by the unit section of $\OO_S$, so each is the identity on its displayed coefficient space.

Write an equation $s$ of $Y$ in the root-character decomposition of $H^0(U,H^2)$. Only indices of total degree zero, one, or two occur, since $L$ is ample. A nonzero degree-two root term multiplies $\delta$ to a nonzero copy of $H^1(R,L^{-2})$; a nonzero degree-one term does so by the preceding isomorphism. Each has nontrivial $\Gamma$-character, with no collision since $445>2$.

If neither type occurs, $s$ comes from $H^0(R,L^2)$. Its three cyclic components have coefficient spaces
\[
 H^0(S,B^2),\qquad H^0(S,B^6),\qquad H^0(S,B^{10}),
\]
by \eqref{eq:iteration}. Multiplication by $\delta$ on the first two gives, respectively, the character-$3$ and character-$4$ summands of $H^1(R,\OO_R)$, identified with these same coefficient spaces by relative duality. The third product has character zero; no vanishing of that product is assumed. If both first components of $s$ vanished, its cyclic index would be two, and its divisor would contain twice the reduced inverse image of the inseparable branch multisection. Its finite flat pullback could not be smooth. Thus smoothness forces a nonzero character-$3$ or character-$4$ component of $\delta s$.

The divisor sequence injects $H^1(U,H^{-2})$ into $H^1(U,\OO_U)$ and identifies its image with the coherent restriction kernel. The class just found lies outside the crystalline image after the conjugate edge: Frobenius permutes nontrivial tame characters, and the root-invariant component reduces to the $\mu_5$ calculation on $R$. Naturality of \eqref{eq:uc} maps it to a nonzero class in $C^2(U)[2]$ whose restriction to $Y$ is zero. This proves the proposition.
\end{proof}

'''
alt=alt.replace(r'\et ale',r"\'etale")
sub('% Included component positive_ranges.tex\n',alt)
# Give a separate short derived explanation of the positive product range.
needle='\\section{A threefold with an integral restriction kernel}'
conenote=r'''\paragraph{The positive product range through its relative cone.}
There is a second way to finish the positive part of Proposition~\ref{prop:criterion}. Its calculation shows that the relative de Rham complex $K^\bullet=\ker(\Omega_Z^\bullet\to i_*\Omega_Y^\bullet)$ has hypercohomology zero in degrees one and two. Put
\[
 R=\operatorname{Cone}\bigl(R\Gamma_{\cris}(Z/W)\to R\Gamma_{\cris}(Y/W)\bigr)[-1].
\]
This is perfect, and its derived reduction modulo $p$ is $R\Gamma(K^\bullet)$ by \citet[Theorem 7.24.2--3]{BerthelotOgus}. For each $j$ its universal-coefficient sequence is
\[
 0\to H^j(R)/p\to H^j(R\otimes_W^{\mathbf L}k)\to H^{j+1}(R)[p]\to0.
\]
The two vanishings and Nakayama give $H^1(R)=H^2(R)=0$ and $H^3(R)[p]=0$. The restriction triangle therefore makes $C^2(Z)\to C^2(Y)$ injective, with cokernel a submodule of the torsion-free module $H^3(R)$. An injection of finite modules over a discrete valuation ring with torsion-free quotient identifies their full torsion subgroups. This proves the same positive conclusion directly from the relative complex.

'''
sub(needle,conenote+needle)
sub('Regularity below is Castelnuovo--Mumford regularity for the specified embedding, with coherent sheaves on the variety viewed as sheaves on its ambient projective space.',r'Regularity below is Castelnuovo--Mumford regularity for the specified embedding, with coherent sheaves on the variety viewed as sheaves on its ambient projective space \citep[Tags 08A3 and 08A6]{Stacks}.')
s=s.replace('None of these hypotheses is supplied by smoothness and very ampleness alone.','Smoothness and very ampleness alone do not imply these hypotheses.')
# The comparison corollary has its own label and an explicit proof.
a=s.index('There are also familiar hypotheses giving the full range')
b=s.index('\n\\section{Questions left',a)
s=s[:a]+r'''\begin{corollary}[Complete intersections and lifts]\label{cor:positive-comparisons}
Let $V\subset\PP^r_k$ be smooth projective of dimension $n\ge2$ and $Y\in|\OO_V(d)|$ smooth, with $d\ge1$. If $V$ is a global complete intersection, then crystalline restriction is an isomorphism below degree $n-1$ and injective with torsion-free cokernel in degree $n-1$. The same holds if $n\le p$ and $V$ lifts smoothly to $W_2(k)$. Without $n\le p$, such a lift gives isomorphism below degree $\min(n,p)-1$ and injection with torsion-free cokernel in that degree. In each indicated degree, restriction identifies the full torsion subgroups.
\end{corollary}
\begin{proof}
Apply the Hodge-equivalence statements of \citet[Definition 2.2.1 and Theorem 2.2.3, pp.~1854--1855]{CotnerZavyalov}, followed by the de Rham filtration and universal-coefficient argument in Theorem~\ref{thm:regularity}. For a global complete intersection, $Y$ is also a global complete intersection: every section of $\OO_V(d)$ lifts to an ambient homogeneous polynomial, as follows from the Koszul resolution and the intermediate cohomology of line bundles on projective space. The comparisons of $V$ and $Y$ with projective space and the triangle of their cones give the Hodge $(n-1)$-equivalence of $Y\to V$. In the lifting case the quoted theorem applies directly and requires no lift of the chosen divisor.
\end{proof}
''' +s[b:]
a=s.index('The mathematics and exposition were produced by GPT-6 Astra Pro')
b=s.index('\n\\begin{thebibliography}',a)
s=s[:a]+r'''The mathematics and text are AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode. On 30 November 2026 the proofs were checked in full with their cited inputs, and separate instances of the same model reconstructed the main statements before seeing these proofs. The precise numerical choice of 445th roots and the stronger degree-one lattice statement also received checks after comparison with the construction. The earlier characteristic-two surface and root-cover proofs were checked by Claude Opus 5.5 (Anthropic), at efforts high and max, on 23 November 2026, as recorded with their permanent statements. No human has checked the mathematics.

Exact arithmetic is reproduced by the \emph{Weak Lefschetz arithmetic checks}, with records of rerunning the earlier \emph{Pole-semigroup certificate} and \emph{Iteration certificate}, at \url{\workbenchurl}. These check finite integer calculations; the geometric and all-degree arguments are the proofs in this paper. Permanent statements and check records are at \url{\recordurl}. Our text and original programs are dedicated to the public domain under CC0 1.0.
''' +s[b:]
# Keep only opened sources in the paper bibliography.
s=re.sub(r'\\bibitem\[Hexagon\(2026\)\]\{Hexagon\}[\s\S]*?(?=\\bibitem)', '',s)
s=re.sub(r'\\bibitem\[Raynaud\(1978\)\]\{Raynaud\}[\s\S]*?(?=\\bibitem)', '',s)
extra=r'''\bibitem[Berthelot and Ogus(1978)]{BerthelotOgus}
Berthelot, P., \& Ogus, A. (1978). \emph{Notes on crystalline cohomology}. Princeton University Press. Corollary 7.9, Theorem 7.24 and Corollary 7.25.
\bibitem[Bhatt(2012)]{Bhatt}
Bhatt, B. (2012). Derived splinters in positive characteristic. \emph{Compositio Mathematica, 148}, 1757--1786. Proposition 7.2. \url{https://arxiv.org/abs/1109.0354}.
\bibitem[Bernasconi and Valloni(2026)]{BV}
Bernasconi, F., \& Valloni, D. (2026). \emph{Brauer--Manin obstruction from failure of Kodaira vanishing in positive characteristic}. Theorem 1.2 and Propositions 3.13--3.14. \url{https://arxiv.org/abs/2605.28278}.
\bibitem[Kweon(2022)]{Kweon}
Kweon, H.~J. (2022). Bounds on the torsion subgroup schemes of N\'eron--Severi group schemes. \emph{Advances in Mathematics, 409}, 108687. Theorem 7.6 and Question 7.7 in arXiv v2, pp.~18--19. \url{https://arxiv.org/abs/2008.01908v2}.
\bibitem[Lauritzen(1996)]{Lauritzen}
Lauritzen, N. (1996). Embeddings of homogeneous spaces in prime characteristics. \emph{American Journal of Mathematics, 118}, 377--387. \S4.2. \url{https://arxiv.org/abs/alg-geom/9502016}.
\bibitem[Lauritzen and Rao(1997)]{LauritzenRao}
Lauritzen, N., \& Rao, A.~P. (1997). Elementary counterexamples to Kodaira vanishing in prime characteristic. \emph{Proceedings of the Indian Academy of Sciences, Mathematical Sciences, 107}, 21--25. \S2. \url{https://arxiv.org/abs/alg-geom/9604012}.
\bibitem[Hexagon(2026)]{PublicSurface}
\emph{Very ample counterexamples to Kodaira vanishing on surfaces in every characteristic, answering a question of Raynaud}. (2026). Hexagon 2611.00936v3, 24 November 2026. Theorems 1, 3 and 4; Corollary 2. AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode, November 2026. \url{https://hexagonmath.org/2611.00936v3}.
\bibitem[Stacks Project Authors(2026)]{Stacks}
The Stacks Project Authors. \emph{The Stacks Project}, revision a04446e. Tags 0FD6, 0FD9, 08A3, 08A6, 07MU, 07MX and 07MY. \url{https://stacks.math.columbia.edu}.
'''
s=s.replace(r'\end{thebibliography}',extra+r'\end{thebibliography}')
s=s.replace(r'\emph{Théorie des topos et cohomologie étale des schémas, tome 3} (SGA 4, Lecture Notes in Mathematics 305)',r'\emph{Théorie des topos et cohomologie étale des schémas}, SGA 4, tomes 2--3, Lecture Notes in Mathematics 270 and 305. Exposés XII, Theorem 5.1; XIV, Theorem 3.1 and Corollary 3.2; XVIII, Theorem 3.2.5 and (3.2.6.2)')
# Clarify the degree range and the persistence of very ampleness used below.
sub('All torsion in these finite $W$-modules is $p$-primary.', 'All torsion in these finite $W$-modules is $p$-primary. Unless otherwise stated, degree indices $d$ are positive integers.')
sub('Consequently $H^1(S,B^t)=0$. Since $B^t$ is very ample,', 'Consequently $H^1(S,B^t)=0$. Also $B^t=B^{441}\\otimes B^{t-441}$ is very ample, since the first factor is very ample and the second is generated. Thus')
sub('both the surface and the indicated locally free sheaves are normal.', 'the base is normal and both sheaves being compared are reflexive.')
sub('Its kernel contains the image of a nonzero homomorphism', 'Its kernel contains the image of a nonzero group homomorphism')
sub('Page locators explicitly marked preprint refer to RIMS Preprint 1736 (2011)', 'All statement and page locators for this item refer to RIMS Preprint 1736 (2011)')
sub('The numerical size of the cover is not intended to be optimal. The following questions are distinct from the assertions proved above.', 'The numerical size of the cover is not intended to be optimal. The following questions are distinct from the assertions proved above. The surface questions also occur in \\citet{PublicSurface}.')
sub('The present calculation gives a sufficient vanishing range but does not determine these intermediate negative cohomology groups and relative de Rham maps.', 'The present calculation gives a sufficient vanishing range but does not determine these intermediate negative cohomology groups and relative de Rham maps. The exact dimensions $h^1(S,L^{-r})$ and $h^1(X,A^{-1})$ for odd $p$ remain to be computed here.')
sub('replacing that basis by fewer sections requires a separate separation argument.', 'replacing that basis by fewer sections requires a separate separation argument. Minimizing the cover degree, irregularity, or embedding dimension are separate problems. The nonempty open set of allowed branch sections also supplies existence over some finite field without specifying that field or a basis; give such explicit equations.')
sub('Finding smaller embeddings with the same two distinct thresholds also remains open here.', r'''Finding smaller embeddings with the same two distinct thresholds also remains open here.

The Picard calculation controls tangent spaces and infinitesimal subgroup schemes. It does not settle the geometric-point question for surfaces in \citet[Question 7.7, p.~19 of arXiv v2]{Kweon}: can restriction to a smooth ample curve have a nontrivial kernel on geometric points? A nonzero infinitesimal kernel alone does not answer this question.''')
# Series-wide unique label convention.
sub('The examples concern small degrees for fixed embeddings. Sufficiently high degree gives an integral theorem.', 'In this section $k$ may be any perfect field of characteristic $p>0$, with $W=W(k)$. The examples concern small degrees for fixed embeddings. Sufficiently high degree gives an integral theorem.')
sub('In each indicated degree, restriction identifies the full torsion subgroups.', r'In each indicated degree, restriction identifies the full torsion subgroups. In the two full-range cases, coherent restriction $H^{n-1}(V,\OO_V)\to H^{n-1}(Y,\OO_Y)$ is also injective.')
sub('In the lifting case the quoted theorem applies directly and requires no lift of the chosen divisor.', r'In the lifting case the quoted theorem applies directly and requires no lift of the chosen divisor. In each full-range case, its form-degree-zero assertion puts the coherent restriction cone in $D^{\ge n-1}$, giving the stated coherent injectivity. All these arguments are valid over the indicated perfect field.')
labels=re.findall(r'\\label\{([^}]+)\}',s)
labelmap={x:x.replace(':','-wl-',1) for x in labels}
labelmap.update({'thm:main':'thm-wl-A','thm:all-primes':'thm-wl-B','thm:intro-injectivity':'thm-wl-C'})
for a,b in labelmap.items():s=s.replace('{'+a+'}','{'+b+'}')
s=s.replace(r'\label{lem-wl-roots}',r'\label{prop-wl-roots}').replace('{lem-wl-roots}','{prop-wl-roots}')
labelmap['lem:roots']='prop-wl-roots'
# Keep prose readable; no archive quotations or internal drafting comments.
s=re.sub(r'^% Included component.*\n','',s,flags=re.M)
assert '\\begin{quote}' not in s
assert 'GPT-6 Astra Pro' not in s
assert '\\et ale' not in s
(P/'VOL_III_B_CRYSTALS_06_weak_lefschetz.tex').write_text(s)
(W/'audits/root/VOL_III_B_CRYSTALS_wl_label_map.json').write_text(json.dumps(labelmap,indent=2))
print('written',len(s.encode()),'bytes',len(re.findall(r'\\label\{',s)),'labels')
