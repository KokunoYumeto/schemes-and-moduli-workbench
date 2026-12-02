"""Independent test of part (b) of the step (Proposition 2.2) by class groups: l = 2, F = Q(sqrt(-35)), Cl(F) = Z/2, B_F = <5>, g = x + 1, n = 2.
f = x^2 - 8 T x + 64 N with 1 + 8 T + 64 N = 5 s^2 (so f(-1) = 5 s^2, roots 8 eta, eta a root of x^2 - T x + N which is irreducible modulo 2 over F_4).
L = F(sqrt(T^2 - 4 N)). Claim: the class of the prime P above 3 in F (the non-trivial class) is not a square in Cl(O_L[1/2]).
Control: for a general L (the same shape, T arbitrary), the class may become a square or trivial.
Fork 1 (5c7e951b), Claude Opus 5.5 at effort max, 1 Dec 2026."""
import random
from cypari import pari

pari.allocatemem(1 << 30)
random.seed(20261201)
pari('w0(y)=0')
F = pari('nfinit(y^2-y+9)')          # y = (1 + sqrt(-35))/2


def inF(a, b):
    return pari('Mod(%d+(%d)*y, y^2-y+9)' % (a, b))


def mul(u, v):
    # (a + b y)(c + d y), y^2 = y - 9
    a, b = u
    c, d = v
    return (a * c - 9 * b * d, a * d + b * c + b * d)


def add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def sc(k, u):
    return (k * u[0], k * u[1])


def irr_mod2(T, N):
    """x^2 - T x + N irreducible over F_4 = F_2[y]/(y^2 + y + 1)"""
    els = [(0, 0), (1, 0), (0, 1), (1, 1)]
    for e in els:
        v = add(add(mul(e, e), sc(-1, mul(T, e))), N)
        if v[0] % 2 == 0 and v[1] % 2 == 0:
            return False
    return True


def classtest(T, N):
    D = add(mul(T, T), sc(-4, N))
    if D == (0, 0):
        return None
    rel = pari('x^2 - Mod(%d+(%d)*y, y^2-y+9)' % D)
    eq = pari('rnfequation')(pari('y^2-y+9'), rel, 1)
    pol, a, k = eq[0], eq[1], eq[2]
    if pol.poldegree() != 4 or not pol.polisirreducible():
        return None
    red = pari('polredbest')(pol, 1)
    bnf = pari('bnfinit')(red[0], 1)
    yL = pari('subst')(a.lift(), 'x', red[1])          # image of y in the reduced field
    P = pari('idealhnf')(bnf, 3, yL)                   # the prime (3, y) of F, extended
    nP = pari('idealnorm')(bnf, P)
    e = pari('bnfisprincipal')(bnf, P, 0)
    cyc = [int(c) for c in bnf.bnf_get_cyc()] if hasattr(bnf, 'bnf_get_cyc') else [int(c) for c in pari('(b)->b.cyc')(bnf)]
    e = [int(c) for c in e]
    two = pari('idealprimedec')(bnf, 2)
    prs = [[int(c) for c in pari('bnfisprincipal')(bnf, p, 0)] for p in two]
    # is e in 2 Cl + <classes of primes above 2>?   (linear algebra over F_2 on the even invariant factors)
    ev = [i for i, c in enumerate(cyc) if c % 2 == 0]
    vec = [e[i] % 2 for i in ev]
    gens = [[p[i] % 2 for i in ev] for p in prs]
    span = {tuple([0] * len(ev))}
    for g in gens:
        span |= {tuple((x + y) % 2 for x, y in zip(s, g)) for s in span}
    return cyc, e, int(nP), len(two), tuple(vec) not in span


ok = bad = skipped = 0
ex = []
tries = 0
while ok + bad < 60 and tries < 20000:
    tries += 1
    s = (random.randrange(-40, 41), random.randrange(-40, 41))
    sl = s
    v = add(sc(5, mul(s, s)), (-1, 0))
    if v[0] % 8 or v[1] % 8:
        continue
    K = (v[0] // 8, v[1] // 8)
    N = (random.randrange(-6, 7), random.randrange(-6, 7))
    T = add(K, sc(-8, N))
    if not irr_mod2(T, N):
        continue
    h = add((-2, 0), sc(-8, T))            # f'(-1)
    I = pari('idealadd')(F, pari('Mod(%d+(%d)*y, y^2-y+9)' % sc(5, sl)), pari('Mod(%d+(%d)*y, y^2-y+9)' % h))
    nI = int(pari('idealnorm')(F, I))
    while nI % 2 == 0:
        nI //= 2
    if nI != 1:
        skipped += 1
        continue
    r = classtest(T, N)
    if r is None:
        continue
    if r[4]:
        ok += 1
    else:
        bad += 1
        ex.append((s, N, r))
    if ok + bad <= 5:
        print('s', s, 'N', N, 'Cl(L)', r[0], 'class of P', r[1], 'norm', r[2], 'primes above 2:', r[3], 'survives:', r[4], flush=True)
print('CONSTRUCTED (with h(-1) prime to 5s, as the Proposition demands): survives', ok, 'dies', bad, 'skipped', skipped, ex[:2], flush=True)
ok = bad = 0
tries = 0
while ok + bad < 60 and tries < 5000:
    tries += 1
    T = (random.randrange(-30, 31), random.randrange(-30, 31))
    N = (random.randrange(-30, 31), random.randrange(-30, 31))
    if not irr_mod2(T, N):
        continue
    r = classtest(T, N)
    if r is None:
        continue
    ok += r[4]
    bad += not r[4]
print('CONTROL (no condition on f(-1)): survives', ok, 'dies', bad, flush=True)
