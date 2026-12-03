r"""Own check, from the definitions, of the factorial inequality quoted from Bannai-Kobayashi (arXiv:0804.4338v3, Proposition 3.3, p. 8)
in 2611.00938 v3 (fork 2, Claude Opus 5.5 at effort max, 2 December 2026).
S(i) = i/(p-1) - i/(e(q-1)) - h + 1/e, q = p^h; v_p(i!) by Legendre's formula computed as a sum of floors.
Reports: failures of v_p(i!) >= S(i) for e <= p-1 (expected none); the set where equality holds (expected {q-1}, and {0..p-1} when h = e = 1);
and failures for e > p-1 (expected, e.g. p = 2, h = 2, e = 2, i = 7)."""
from fractions import Fraction as Fr


def vfact(p, n):
    s, k = 0, p
    while k <= n:
        s += n // k
        k *= p
    return s


bad_small_e, eq_report, bad_large_e = [], [], []
for p in (2, 3, 5, 7, 11):
    for h in (1, 2, 3):
        q = p ** h
        top = 6 * q + 50
        for e in range(1, p + 4):
            eqs = []
            for i in range(0, top):
                S = Fr(i, p - 1) - Fr(i, e * (q - 1)) - h + Fr(1, e)
                v = vfact(p, i)
                if v < S:
                    (bad_small_e if e <= p - 1 else bad_large_e).append((p, h, e, i, v, S))
                if v == S:
                    eqs.append(i)
            if e <= p - 1:
                expected = list(range(0, p)) if (h == 1 and e == 1) else [q - 1]
                if eqs != expected:
                    eq_report.append((p, h, e, eqs[:12], expected[:12]))
print("e <= p-1: failures of the inequality:", len(bad_small_e), bad_small_e[:5])
print("e <= p-1: equality sets differing from the expected one:", len(eq_report), eq_report[:5])
print("e > p-1: failures:", len(bad_large_e), "first:", bad_large_e[:3])
x = [r for r in bad_large_e if r[:4] == (2, 2, 2, 7)]
print("the audit's witness p=2,h=2,e=2,i=7:", x)
