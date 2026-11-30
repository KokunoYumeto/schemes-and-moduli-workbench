# Xi-function determinant: statement-only reconstruction packet

Prepared after Paper XIV passed its publication gate on30November2026 at00:20:31UTC. This packet contains statements and explicit standard inputs only. No target proof is included. Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by the runtime. Earlier Paper XIV operator-theory exposure is retained as prior knowledge, not represented as global mathematical blindness.

Do not read TRACE_DET source, caches or another worker's proof before preserving the original. Reconstruct and attack the statements below. State every further standard input used. Preserve the complete original with timestamp/hash and read-only mode before external proof/source exposure; write the later audit separately. Record failed attempts and any correction without rewriting the sealed original.

## Standard zeta inputs allowed as explicit hypotheses

Let

    xi(s) = (1/2) s(s−1) pi^(−s/2) Gamma(s/2) zeta(s),
    Xi(t) = xi(1/2 + i t).

Use the standard facts: xi is entire of order one, xi(s)=xi(1−s), conjugation symmetry holds, xi(0)=xi(1)=1/2 and xi(1/2) is nonzero; all zeros rho lie in0<Re(rho)<1 and none is real. Counted with multiplicity in0<Im(rho)<=T,

    N(T) = (T/(2pi)) log(T/(2pi)) − T/(2pi) + O(log T).

The usual completed zeta functional equation and the absolutely convergent logarithmic-derivative series for Re(s)>1 may be used, but state the dependency. No Riemann hypothesis, claimed recent proof of it, prime number theorem or simple-zero assumption is granted. The standard compact/trace-class facts already encountered in Paper XIV may be used with precise scope. If a stronger entire-function factorization theorem is needed, identify it explicitly rather than silently assuming it.

Define G(w)=Xi(sqrt(w))/Xi(0), independent of the square-root choice by evenness. Choose one gamma_j from each pair{gamma,−gamma} of zeros of Xi, with its multiplicity. Define B on ell^2(J) by B e_j=gamma_j^(−2)e_j.

## A. Zero-based trace-class realization and its positivity boundary

B is normal and trace class, and det(I−wB)=G(w) for all complex w. On L^2(0,1), a unitarily equivalent realization has continuous kernel

    2 sum_j gamma_j^(−2) sin(pi j x) sin(pi j y).

Check enumeration, multiplicities, convergence, integral action and equality of determinants. B is positive if and only if RH. Under RH, Tr(B^n)=sum_j gamma_j^(−2n)>0 for every n>=1. Every trace-class T with the same ordinary Fredholm determinant has these same power traces. Such T need not be positive, even under RH; give an explicit counterexample covering repeated zeros.

## B. The affine-variable obstruction

There are no trace-class T, nonzero complex c and complex a satisfying

    Xi(t)=c det(I+(t−a)T)

for all complex t. The claim concerns the ordinary trace-class determinant, not a regularized determinant. Check finite shifts, exact zero multiplicities and reciprocal mass.

## C. Completed determinant, resolvent and Li coefficients

The operator C=B(I+B/4)^(−1) is well defined, normal and trace class. For every complex s,

    det(I−s(1−s)C)=2xi(s).

Away from zeros,

    xi'(s)/xi(s)=(2s−1)Tr[C(I−s(1−s)C)^(−1)].

For n>=1 define the Li coefficient by

    lambda_n=(1/(n−1)!) (d^n/ds^n)[s^(n−1)log xi(s)] at s=1.

Let T_n denote the Chebyshev polynomial of the first kind and P_n(x)=2−2T_n(1−x/2). Prove

    lambda_n=Tr(P_n(C))=Tr[2I−2T_n(I−C/2)].

The bracket is interpreted as one trace-class polynomial, not a difference of traces of two identities. Under RH, P_n(C) is positive and lambda_n>0. Check normalization at s=0, the exact factor two, all signs and the relation between paired zeros and multiplicities.

## D. A sufficient positive approximation criterion

If positive finite-rank A_N on one common Hilbert space converge in trace norm to T, then T is positive and their ordinary determinants converge locally uniformly to det(I−wT). Check the bound on |w|<=R,

    |det(I−wA_N)−det(I−wT)|
      <= R ||A_N−T||_1 exp(R max(||A_N||_1,||T||_1)).

This alone does not identify the limit with G. Make the required separate identification explicit.

## E. A prime-weighted family and its zero-counting obstruction

Given pairwise orthogonal rank-one projections P_n for n>=2, let Lambda be the von Mangoldt function. For Re(s)>1 set

    A(s)=sum_(n>=2) Lambda(n)n^(−s)P_n,
    A_N(s)=sum_(2<=n<=N) Lambda(n)n^(−s)P_n.

A(s) is normal and trace class, its trace is−zeta'(s)/zeta(s), and

    ||A(s)−A_N(s)||_1=sum_(n>N) Lambda(n)n^(−Re(s)),
    D_s(w)=det(I−wA(s))=product_(n>=2)(1−w Lambda(n)n^(−s)).

For real s>1 the operators and all finite approximants are positive. At s=2, D_2 cannot be G after any fixed nonzero rescaling of w and multiplication by a zero-free entire function. Prove the obstruction using the stated zero count and Lambda(n)<=log n, without RH or the prime number theorem. No source-specific convolution realization is asserted in this packet; that requires its own definitions and hypotheses.
