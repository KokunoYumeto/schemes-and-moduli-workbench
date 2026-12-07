# Independent verification of the noninvertible determinant citation repair

## Verdict and exact source identity

**PASS. No mandatory mathematical repair was found in the literal C3 insertion.** The current introduction qualification, the completed-square regularization, the two ordered cutoff limits, the arbitrary-factor modulus identities, and the unchanged arbitrary-semifinite reduction agree with the independent derivation below.

This is a new nonauthor mathematical check for paper 1. The initial two-cutoff argument was reconstructed before reading the foundation worker's new complete repair. A separate checking instance verified the cutoff estimates, domains, second-limit ordering, and zero cases. I then read the foundation record and the actual inserted TeX and checked the shorter resolvent/adjoint argument directly. This record makes no new primary-source reading claim and does not edit the manuscript.

The actual reviewed manuscript is `next_version/lidskiis_trace_formula_and_the_fuglede_kadison_determinant.tex` in this paper directory.

| Source state | Bytes | SHA-256 |
|---|---:|---|
| First literal C3 read | 50,578 | `9616a7318d9b01f4f8d6acd38ff2ed1af9cc2c60a2310108642b7b36db76a37a` |
| Current source selected for the final build | 50,687 | `82cf431a3e50644fe135f8f06d038fa6ecd736840c42e76e130e60e36e55fc83` |

**Exact two-hash relation checked:** replacing only the current two-line closing audit-history sentence by the preceding one-line sentence recreates the first byte count and SHA-256 exactly. The change adds the account of the Azamov corrections and their separate review. All mathematical and citation-repair text is byte-identical between these two states.

The replaced text was:

```text
semicontinuity credit and the HKS page correction, and had a separate instance check the revised wording.
```

The current text is:

```text
semicontinuity credit and the HKS page correction, supplied the explicit corrections to Azamov's determinant
definition and noninvertible argument, and had separate instances check the revised wording and argument.
```

The foundation comparison input was `records/FRESH_SOURCE_REVALIDATION_AZAMOV_HKS_HARPE.md`, SHA-256 `d2b778f8bdab5bbb2de928f23283f123a2feeb5aa4444b8d23b68fc6879d0750` at the time of this read. Its direct source checks provide the bibliographical evidence. The following calculations independently check the mathematics used in the repair.

## 1. Setting and permitted inputs

Let \(M\) be a von Neumann algebra with a faithful normal semifinite trace \(\tau\), and write
\[
J=M\cap L^1(\tau),\qquad D=I+J,\qquad D_+=\{C\in D:C\ge0\}.
\]
For \(C\in D_+\), define the logarithmic trace by its spectral integral:
\[
\ell(C)=\tau(\log^+C)-\tau(\log^-C)\in[-\infty,\infty),
\]
where \(\log^-t=\max(-\log t,0)\), with value \(+\infty\) at zero. Negative-part traces are defined by increasing bounded spectral truncations. Thus kernels are included without requiring an unbounded logarithm to be a bounded operator. Set
\[
d(C)=e^{\ell(C)},\qquad \Delta(A)=d(|A|),\qquad e^{-\infty}=0.
\]

The product-law input is HKS's law for **invertible** elements of \(D\), with its spectral-logarithm identification. The limiting input is the independently proved positive-cone Theorem B. Its proof uses resolvents, spectral integration, and operator-log concavity; it uses no determinant product identity.

The initial derivation also used the assigned unitary polar-extension lemma. After comparison with the foundation record, the directly checked adjoint proof in Section 4 removes that additional input and works in the given semifinite algebra. Both routes give the same cutoff argument.

## 2. Domains, finite positive parts, and the definition defect

The bounded trace ideal is closed under multiplication by bounded operators. In particular,
\[
(I+K)(I+L)-I=K+L+KL\in J.
\]
For \(A=I+K\in D\),
\[
A^*A-I=A^*K+K^*\in J,
\qquad
|A|-I=(A^*A-I)(|A|+I)^{-1}\in J.
\]
The inverse in the last expression has norm at most 1. Consequently
\[
\||A|-I\|_1\le(\|A\|+1)\|A-I\|_1.
\]
The scalar inequality \(\log^+t\le|t-1|\) gives
\[
\tau(\log^+|A|)\le\||A|-I\|_1<\infty,
\qquad
0\le\Delta(A)\le e^{\||A|-I\|_1}<\infty.
\]
Every determinant appearing below is therefore finite and nonnegative. Scalar products involving a zero determinant are ordinary products in \([0,\infty)\).

For ambient-invertible \(A\in D\),
\[
A^{-1}-I=-A^{-1}(A-I)\in J.
\]
This gives the exact inverse needed to apply the HKS invertible-group result to the approximating factors.

The reported definition defect has the following independent explicit witness. In \(L^\infty(0,1)\) with integral trace, take \(C(t)=t\). Then
\[
\|C-I\|_1=\frac12,
\qquad
\int_0^1-\log t\,dt=1,
\qquad
\Delta(C)=e^{-1}.
\]
For every \(r>0\), the set where \(-\log t>r\) is \((0,e^{-r})\), which has positive measure. Thus \(-\log C\) is integrable and unbounded. Testing its membership in the bounded ideal assigns the reported erroneous zero value. The repaired definition tests the extended negative spectral integral, which equals 1 here.

## 3. Positive order and convergence, independently of multiplicativity

For \(r>0\), set
\[
q_r(C)=\log\frac{C+rI}{1+r}.
\]
Scalar functional calculus gives
\[
|q_r(C)|\le r^{-1}|C-I|,
\qquad
\|q_r(C)\|_1\le r^{-1}\|C-I\|_1.
\]
Thus each regularized logarithm has a finite trace. Its positive part converges under domination by \((C-I)_+\); the absolute value of its negative part increases to the negative logarithmic part as \(r\downarrow0\). Hence
\[
\tau q_r(C)\longrightarrow\ell(C),
\]
including \(\ell(C)=-\infty\).

Operator-log monotonicity follows here from inverse order in the resolvent formula. For \(0\le C\le E\) in \(D\), it gives \(q_r(C)\le q_r(E)\). Taking the finite traces and then the preceding limits proves
\[
\ell(C)\le\ell(E).
\]
All comparisons occur before traces are taken; no multiple of an infinite \(\tau(I)\) is subtracted.

For a decreasing sequence \(C_n\in D_+\) with \(C_n\to C\in D_+\) in trace norm, order and Theorem B give
\[
\ell(C)\le\ell(C_n),
\qquad
\limsup_n\ell(C_n)\le\ell(C).
\]
Consequently
\[
\ell(C_n)\downarrow\ell(C),\qquad d(C_n)\longrightarrow d(C).
\]
At \(\ell(C)=-\infty\), the upper-semicontinuity inequality forces \(\ell(C_n)\to-\infty\), so \(d(C_n)\to0\). No finite-logarithm hypothesis has been inserted.

## 4. Adjoint invariance before the product proof

### Direct resolvent verification

Put \(P=A^*A\), \(Q=AA^*\) for \(A\in D\), and for \(c>0\) write
\[
R_P(c)=(P+cI)^{-1},\qquad R_Q(c)=(Q+cI)^{-1}.
\]
Both \(P-I\) and \(Q-I\) are in \(J\). Intertwining gives
\[
A R_P(c)A^*=Q R_Q(c)=I-cR_Q(c),
\qquad
P R_P(c)=I-cR_P(c).
\]
Therefore, with \([X,Y]=XY-YX\),
\[
c(R_P(c)-R_Q(c))
=[A R_P(c),A^*]
=[A R_P(c),A^*-I].
\]
The final commutator is trace class: its first factor is bounded and its second lies in \(J\). Basic trace cyclicity gives
\[
\tau(R_P(c)-R_Q(c))=0.
\]

The resolvent identity supplies the integrable estimate
\[
\|R_P(c)-R_Q(c)\|_1\le c^{-2}\|P-Q\|_1.
\]
For fixed \(r>0\), integrate with \(c=r+t\), \(t\ge0\). The logarithm difference is a trace-norm convergent integral because \(\int_0^\infty(r+t)^{-2}\,dt=r^{-1}\). Thus
\[
\tau q_r(P)=\tau q_r(Q),
\qquad
\ell(P)=\ell(Q)
\]
after \(r\downarrow0\). Direct spectral scaling gives
\[
\ell(|A|^2)=2\ell(|A|),\qquad
\Delta(A)=\exp\!\left(\frac12\ell(A^*A)\right).
\]
These equalities retain the value \(-\infty\). We have proved
\[
\boxed{\Delta(A^*)=\Delta(A)}
\]
using only trace cyclicity, resolvents, and spectral limits.

### Check of the initially assigned polar route

The assigned unitary extension \(A=U|A|\) also gives the exact formulas
\[
|A^*|=U|A|U^*,\qquad
U-I=(A-I)+U(I-|A|)\in J.
\]
Unitary invariance of the positive and negative spectral integrals proves the same adjoint identity, including infinite negative integral. The source worker confirmed Lemma 1.7.7 at printed p.56 under Azamov's standing separable-representation convention. The direct resolvent derivation above does not require that convention or the polar-extension lemma.

## 5. Spectral floors: exact estimates and domains

Fix \(S\in D_+\), let \(a_S=\|S-I\|_1\), and for integers \(n\ge2\) set
\[
S_n=\max(S,n^{-1}I),\qquad p_n=1_{[0,1/n)}(S).
\]
All these operators are functions of \(S\). Pointwise scalar inequalities give
\[
|S_n-I|\le|S-I|,\qquad
0\le S_n-S\le\frac1n|S-I|,
\]
and
\[
(1-1/n)p_n\le |S-I|p_n.
\]
Hence
\[
S_n\in D_+,\qquad S_n\ge n^{-1}I,\qquad
\tau(p_n)\le\frac{n}{n-1}a_S,
\]
\[
\|S_n-S\|\le\frac1n,
\qquad
\|S_n-S\|_1\le\frac{a_S}{n}.
\]
The manuscript's weaker bound \(a_S/(n-1)\) follows immediately. It is valid at every stated \(n\ge2\).

For the squared floors, the direct scalar estimate is
\[
0\le S_n^2-S^2\le n^{-2}p_n.
\]
Consequently
\[
\|S_n^2-S^2\|\le n^{-2},\qquad
\|S_n^2-S^2\|_1\le\frac{a_S}{n(n-1)}.
\]
The sequences \(S_n\) and \(S_n^2\) decrease to \(S\) and \(S^2\), respectively, by their scalar functional-calculus formulas.

For any positive \(T\in D\), define
\[
P_n=T S_n^2T,\qquad P=T S^2T.
\]
Their domains are certified by
\[
P_n-I=T(S_n^2-I)T+(T^2-I)\in J,
\qquad
P-I=T(S^2-I)T+(T^2-I)\in J.
\]
Congruence preserves positive order, so \(P_n\downarrow P\), and
\[
\|P_n-P\|\le\frac{\|T\|^2}{n^2},\qquad
\|P_n-P\|_1\le\frac{\|T\|^2a_S}{n(n-1)}.
\]
These are convergence in operator norm, trace norm, and their sum. Section 3 gives \(d(P_n)\to d(P)\) and \(\Delta(S_n)\to\Delta(S)\).

The projection \(p_n\) includes the kernel of \(S\); no injectivity assumption is used. At the endpoint spectral value \(1/n\), the floor difference vanishes, so the chosen half-open spectral interval is exact.

## 6. The two positive-factor limits

### First limit: arbitrary positive first factor, invertible positive second factor

Fix positive invertible \(T\in D\). HKS applies to the two invertible elements \(S_n,T\):
\[
\Delta(S_nT)=\Delta(S_n)\Delta(T).
\]
The definition and Section 5 give
\[
\Delta(S_nT)=\exp\!\left(\frac12\ell(TS_n^2T)\right)
\longrightarrow
\exp\!\left(\frac12\ell(TS^2T)\right)=\Delta(ST).
\]
Passing to the limit proves
\[
\Delta(ST)=\Delta(S)\Delta(T)
\]
for the stated first-stage factors, including \(\Delta(S)=0\).

### Second limit: both positive factors arbitrary

Now take \(S,T\in D_+\) and \(T_m=\max(T,m^{-1}I)\). The first stage gives
\[
\Delta(ST_m)=\Delta(S)\Delta(T_m).
\]
Adjoint invariance, already established independently, gives
\[
\Delta(ST_m)=\Delta(T_mS)
=\exp\!\left(\frac12\ell(S T_m^2S)\right).
\]
The operators \(S T_m^2S\) decrease to \(ST^2S\) with exactly the estimates of Section 5 after exchanging \(S,T\). Hence
\[
\Delta(ST_m)\longrightarrow\Delta(TS)=\Delta(ST),
\qquad
\Delta(T_m)\longrightarrow\Delta(T).
\]
The resulting identity is
\[
\boxed{\Delta(ST)=\Delta(S)\Delta(T)\qquad(S,T\in D_+).}
\]
The ordered chain in this stage is \(S T_m^2S\). The argument does not assign an order to \(T_mS^2T_m\). The actual C3 text uses the required chain.

## 7. Arbitrary factors and zero cases

For arbitrary \(A,B\in D\), all moduli and all products below remain in \(D\). The exact operator identities are
\[
(AB)^*(AB)=(|A|B)^*(|A|B),
\]
\[
(B^*|A|)^*(B^*|A|)
=|A|BB^*|A|
=(|B^*||A|)^*(|B^*||A|).
\]
Using those identities, adjoint invariance, and the proven positive-factor law,
\[
\begin{aligned}
\Delta(AB)
&=\Delta(|A|B)
=\Delta(B^*|A|)
=\Delta(|B^*||A|)\\
&=\Delta(|B^*|)\Delta(|A|)
=\Delta(B)\Delta(A).
\end{aligned}
\]
This proves the required product identity on all of \(D\). It also independently verifies the exact modulus chain printed in C3.

For completeness, the initially assigned polar reduction gives the same equation: \(A=US\), \(B=VT\) imply
\[
AB=UV(V^*SV)T,\qquad |AB|=|(V^*SV)T|,
\]
with \(V^*SV\in D_+\) and \(\Delta(V^*SV)=\Delta(S)\). The modulus-chain proof above reaches the conclusion without the polar-extension premise.

Every scalar limit takes place in \([0,\infty)\). A nonzero kernel contributes an infinite negative logarithmic integral, and an infinite negative integral can also occur without a kernel. Both situations were included in Section 3. Thus factors with zero determinant, and products with zero determinant, are covered without division by a determinant or a \(0\cdot\infty\) convention.

## 8. Nonauthor check of the actual completed-square repair

The actual source's introduction, lines 114–120, now qualifies the Azamov citation by the definition and continuity-proof corrections in Section 4. The following check addresses the literal inserted proof, lines 391–452, rather than only the intended result.

For \(A=I+K\), the insertion defines
\[
X_\epsilon(A)=A^*A+\epsilon K^*K
=I+K+K^*+(1+\epsilon)K^*K.
\]
Its stated completed square is exact:
\[
X_\epsilon(A)
=(1+\epsilon)\bigl(K+(1+\epsilon)^{-1}I\bigr)^*
\bigl(K+(1+\epsilon)^{-1}I\bigr)
+\frac{\epsilon}{1+\epsilon}I.
\]
Thus \(X_\epsilon-I\in J\) and \(X_\epsilon\ge c_\epsilon I\), where \(c_\epsilon=\epsilon/(1+\epsilon)>0\). Its logarithm has a finite trace.

The sum-norm continuity asserted in the text follows from the exact estimate
\[
\begin{aligned}
\|X_\epsilon(A')-X_\epsilon(A)\|_1
\le&\bigl(\|A'\|+\|A\|\\
&+\epsilon(\|A'-I\|+\|A-I\|)\bigr)\|A'-A\|_1,
\end{aligned}
\]
combined with
\[
|\tau(\log X-\log Y)|\le c^{-1}\|X-Y\|_1
\quad(X,Y\ge cI).
\]
The latter bound comes from the trace-norm convergent resolvent difference, whose integrand is bounded by \((c+t)^{-2}\|X-Y\|_1\). Sum-norm convergence keeps the displayed operator-norm coefficients bounded.

For \(0<\delta<1\), \(B_\delta=\max(|A|,\delta I)\) lies in \(D\), and \(B_\delta^2\ge A^*A\). Hence the inserted order sandwich is valid:
\[
\ell(|A|)\le f_\epsilon(A)
\le\frac12\tau\log(B_\delta^2+\epsilon K^*K),
\qquad f_\epsilon(A)=\frac12\tau\log X_\epsilon(A).
\]
For fixed \(\delta\), the upper expression tends to \(\ell(B_\delta)\) as \(\epsilon\downarrow0\). More explicitly, its trace-log difference is bounded in absolute value by
\[
\delta^{-2}\epsilon\|K^*K\|_1.
\]
Then \(\ell(B_\delta)\to\ell(|A|)\) as \(\delta\downarrow0\), with the negative part treated monotonically and the positive part fixed. Since \(f_\epsilon\) increases with \(\epsilon\),
\[
\ell(|A|)=\inf_{\epsilon>0}f_\epsilon(A).
\]
The infimum of these continuous real-valued functions is upper semicontinuous in the sum norm, including at \(-\infty\). This step invokes no product identity. The actual scalar check at \(A=2\), namely \(f_\epsilon(2)=\frac12\log(4+\epsilon)>\log2\), correctly demonstrates why the omitted limits in the printed source matter.

The C3 product paragraph then uses the same ordered two-floor argument as Sections 5–7. Its cited adjoint invariance is valid with the corrected spectral definition; Section 4 supplies an independent direct proof. The actual inserted passage can remain as written. No additional polar-extension assertion or replacement of Theorem B is required.

## 9. Unchanged arbitrary-semifinite reduction: no circularity

The actual source's lines 454–464 transfer the repaired separable-representation result. The construction itself uses only the trace ideal, spectral projections, normality, and the GNS representation.

Write \(A=I+K\), \(B=I+L\). The projections
\[
e_n=1_{[1/n,\infty)}(|K|)\vee1_{[1/n,\infty)}(|K^*|)
\vee1_{[1/n,\infty)}(|L|)\vee1_{[1/n,\infty)}(|L^*|)
\]
increase and have finite trace. The estimate
\[
\tau(e_n)\le2n(\|K\|_1+\|L\|_1)
\]
follows from the spectral cutoff bounds and subadditivity of trace on projection joins. Their supremum \(e\) supports \(K,L\) on both sides. When \(e=0\), both factors equal \(I\).

For \(e\ne0\), put \(M_0=W^*(e,K,L)\subset eMe\). The projections \(e_n\) belong to \(M_0\). For \(x\in M_0^+\),
\[
x^{1/2}e_nx^{1/2}\uparrow x,
\qquad
\tau(x^{1/2}e_nx^{1/2})
=\tau(e_nxe_n)\le\|x\|\tau(e_n)<\infty.
\]
This proves semifiniteness of the restricted trace; faithfulness and normality are inherited.

The positive normal functional
\[
\varphi(x)=\sum_{n\ge1}\frac{2^{-n}\tau(e_nxe_n)}{1+\tau(e_n)}
\]
is bounded. It is faithful because \(\varphi(x)=0\) for \(x\ge0\) forces \(x^{1/2}e_n=0\) for every \(n\), then \(x=0\). Dividing by \(\varphi(e)>0\) gives a faithful normal state. Its GNS representation is faithful and normal. The generated unital \(C^*\)-algebra is separable, and Kaplansky density gives density of its vectors in the GNS space; hence that Hilbert space is separable.

The restricted trace transports through this faithful normal representation. The already repaired separable product theorem applies there. Spectral functional calculus and the transported trace preserve the two logarithmic integrals separately. Finally,
\[
A=(e+K)\oplus I_{1-e},\qquad
B=(e+L)\oplus I_{1-e},
\]
and the complementary identity block contributes zero to both logarithmic parts, including when the corner's negative integral is infinite.

Thus the reduction does not use arbitrary-semifinite multiplicativity to construct the algebra, trace, representation, or logarithmic identification. Its final input is the separable result already repaired in the preceding paragraph. No circular use was found. The direct resolvent route in this record also proves the adjoint step in arbitrary \(M\), but that additional observation is not needed to validate the existing reduction.

## 10. Dependency check and disposition

| Step | Inputs used | Product-law dependence |
|---|---|---|
| Domain of modulus and logarithmic trace | Ideal property; spectral calculus | None |
| Positive-cone Theorem B and log order | Resolvents; trace estimates; spectral convergence; operator concavity | None |
| Adjoint invariance | Trace cyclicity; integrable resolvent differences; spectral limits | None |
| Invertible approximating products | HKS invertible law | Invertible factors only |
| First and second floor limits | Positive order and upper semicontinuity; adjoint invariance in the second limit | Only the earlier invertible/first-stage cases |
| General-factor reduction | Exact modulus identities and adjoint invariance | Proven positive-factor law |
| Corner/GNS transfer | Trace and representation construction | Repaired separable case at the final application |

**Recommendation for the paper:** retain the actual C3 passage at the current source hash. It states the needed citation qualification and supplies a valid bounded repair. The additional estimates and direct adjoint calculation in this record independently substantiate its compressed steps. There is no mandatory mathematical edit to delay the final build.

This verdict covers the identified citation repair, its zero cases and dependencies, and the arbitrary-semifinite transfer. It is not a claim that every line of Azamov's thesis has been audited. No later-paper work was performed.
