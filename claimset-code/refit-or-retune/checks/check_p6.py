"""Exact check of the algebra of Proposition 6 (plan PL5; statements H7, H8 and H9).

Random examples with exact fractions. The estimation errors of model (a) at origins t-1 and t and
of model (b) at origin t have a joint discrete distribution with K outcomes, each with expectation
zero in every series. Expected MSE and expected MSRE are computed from their definitions and
compared with (6.1) and with (6.2) + (6.3). The persistences involve square roots, so in (6.3)
rho * sqrt(V * V) is written as the cross moment it is defined from, and the bound of part 3 is
checked as interaction^2 <= 4 * A * G. It is a check of the algebra on examples, not a proof.
"""
import json, os, random, shutil
from fractions import Fraction as F

def vec(rng, n, s=4): return [F(rng.randint(-20, 20), s) for _ in range(n)]
def sub(x, y): return [a - b for a, b in zip(x, y)]
def add(x, y): return [a + b for a, b in zip(x, y)]
def dot(x, y): return sum(a * b for a, b in zip(x, y)) / len(x)

def centred(rng, K, n, p):
    raw = [vec(rng, n) for _ in range(K)]
    means = [sum(p[k] * raw[k][i] for k in range(K)) for i in range(n)]
    return [[raw[k][i] - means[i] for i in range(n)] for k in range(K)]

def example(rng, small_change):
    n = rng.randint(1, 6); K = rng.randint(2, 5)
    w = [rng.randint(1, 5) for _ in range(K)]; p = [F(x, sum(w)) for x in w]
    E = lambda f: sum(p[k] * f(k) for k in range(K))
    va0, va1, vb1 = centred(rng, K, n, p), centred(rng, K, n, p), centred(rng, K, n, p)
    xa1, xb1 = vec(rng, n), vec(rng, n)
    xa0 = sub(xa1, vec(rng, n, 40)) if small_change else vec(rng, n)   # small change makes G > 4A common
    noise = F(rng.randint(0, 40), 4)
    # part 1: expected MSE of each model at origin t, from the definition
    mse = lambda x, v: noise + E(lambda k: dot(add(x, v[k]), add(x, v[k])))
    d61 = abs((mse(xb1, vb1) - mse(xa1, va1)) - (dot(xb1, xb1) - dot(xa1, xa1) + E(lambda k: dot(vb1[k], vb1[k])) - E(lambda k: dot(va1[k], va1[k]))))
    # part 2: expected MSRE under a switch and under re-estimating, from the definition
    def emsre(x1, v1):
        dx = sub(x1, xa0)
        return E(lambda k: dot(add(dx, sub(v1[k], va0[k])), add(dx, sub(v1[k], va0[k]))))
    g = sub(xb1, xa1); dxaa = sub(xa1, xa0)
    G, A, inter = dot(g, g), dot(dxaa, dxaa), 2 * dot(dxaa, g)
    Vb = E(lambda k: dot(vb1[k], vb1[k])); Va = E(lambda k: dot(va1[k], va1[k]))
    cab = E(lambda k: dot(vb1[k], va0[k])); caa = E(lambda k: dot(va1[k], va0[k]))
    d62 = abs((dot(sub(xb1, xa0), sub(xb1, xa0)) - A) - (G + inter))
    d623 = abs((emsre(xb1, vb1) - emsre(xa1, va1)) - (G + inter + Vb - Va - 2 * (cab - caa)))
    bound_fails = inter * inter > 4 * A * G
    G_neg = G < 0 or (G == 0 and any(x != 0 for x in g))
    big = G > 4 * A
    return d61, d62, d623, bound_fails, G_neg, big, (big and G + inter <= 0), inter

def main():
    rng = random.Random(20261217)
    N = 500
    m = [F(0)] * 3; fails = neg = nbig = bigfail = pos = negi = 0
    for j in range(2 * N):
        d61, d62, d623, bf, gn, big, bgf, inter = example(rng, j % 2 == 1)
        m = [max(a, b) for a, b in zip(m, (d61, d62, d623))]
        fails += bf; neg += gn; nbig += big; bigfail += bgf; pos += inter > 0; negi += inter < 0
    cond = {"examples": 2 * N, "arithmetic": "exact fractions"}
    results = [
        {"variable": "largest absolute difference between the change in expected MSE and equation (6.1)", "value": float(m[0]), "conditions": cond},
        {"variable": "largest absolute difference between the change in the misspecification term of the expected MSRE and equation (6.2)", "value": float(m[1]), "conditions": cond},
        {"variable": "largest absolute difference between the change in expected MSRE and the sum of equations (6.2) and (6.3)", "value": float(m[2]), "conditions": cond},
        {"variable": "examples in which the gap is negative, or zero with different misspecification errors", "value": float(neg), "conditions": cond},
        {"variable": "examples in which the interaction is below minus two square roots of A times G", "value": float(fails), "conditions": cond},
        {"variable": "examples with G above 4A", "value": float(nbig), "conditions": cond},
        {"variable": "examples with G above 4A in which equation (6.2) is not positive", "value": float(bigfail), "conditions": cond},
        {"variable": "examples with a positive interaction", "value": float(pos), "conditions": cond},
        {"variable": "examples with a negative interaction", "value": float(negi), "conditions": cond},
    ]
    print(json.dumps([(r["value"], r["variable"]) for r in results], indent=0))
    path = os.environ.get("CLAIMSET_RESULTS")
    if path:
        with open(path, "w") as f:
            json.dump(results, f)
    run_dir = os.environ.get("CLAIMSET_RUN_DIR")
    if run_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copy(os.path.join(here, "..", "proofs", "proposition-6.md"), os.path.join(run_dir, "proposition-6.md"))

if __name__ == "__main__":
    main()
