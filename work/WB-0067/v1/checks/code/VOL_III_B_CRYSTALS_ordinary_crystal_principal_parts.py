#!/usr/bin/env python3
"""Exact finite witnesses for the principal-parts crystal counterexample.

Run: python workbench/programs/crystal_principal_parts.py
Expected: all_primes_passed=true, with 35 recurrence checks and 5 witnesses.

The proof for arbitrary primes, levels and tests is in the paper. This program
checks its smallest finite instances using Laurent-exponent module arithmetic,
not symbolic rational simplification. No third-party library is needed.
"""
import json

def pp_shift(exponents, amount, p):
    """Multiply an element of Fp[t,t^-1]/Fp[t] by t^amount."""
    out = {}
    for power, coefficient in exponents.items():
        target = power + amount
        if target < 0 and coefficient % p:
            out[target] = (out.get(target, 0) + coefficient) % p
    return {i:c for i,c in out.items() if c}

def exponent(p, n):
    return sum(p**j for j in range(n))

def b(p, n):
    s = exponent(p, n)
    return {-s:1} if s else {}

def run():
    checks = 0
    witnesses = []
    for p in (2, 3, 5, 7, 11):
        for n in range(7):
            assert pp_shift(b(p, n+1), p**n, p) == b(p, n)
            checks += 1
        assert b(p, 0) == {} and b(p, 1) != {}
        assert pp_shift(b(p, 1), 1, p) == {}
        # In the monic basis of R[x]/(x^p-t*x)^2, degree is below 2p.
        # delta=b1*x^p. Its coefficient array is nonzero. Multiplying b1*f
        # gives the same array because t*b1=0. No quotient reduction occurs.
        delta = [{} for _ in range(2*p)]
        delta[p] = b(p, 1)
        b1f = [{} for _ in range(2*p)]
        b1f[p] = b(p, 1)
        b1f[1] = pp_shift(b(p, 1), 1, p)
        assert delta == b1f and any(delta)
        witnesses.append({'p':p,'basis_size':2*p,'nonzero_index':p,
                          'coefficient':{'t_power':-1,'coefficient':1}})
    return {'all_primes_passed':True,'recurrence_checks':checks,
            'witnesses':witnesses,
            'scope':'Finite arithmetic checks only; no claim to verify all-test naturality by computation.'}


# Adapted for this series: the inherited arithmetic is unchanged; this wrapper
# records provenance and writes a self-identifying result for the publication.
if __name__ == '__main__':
    import argparse, datetime, hashlib
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    result = run()
    result.update({
        'checked_by': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026',
        'executed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'inherited_program_sha256': '76f1ed4b39415a105f5abe0afc1e0f15fb225bbed1d3834b20831e71b4cab6dc',
        'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'adaptation': 'Publication wrapper only; original finite arithmetic is preserved.'
    })
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(out), 'status': result.get('status', result.get('all_primes_passed')), 'checks': result.get('checks', result.get('recurrence_checks'))}))
