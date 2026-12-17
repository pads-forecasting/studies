"""Exact check of the algebra of Proposition 4 (plan PL4; statement H6).

Random examples with exact fractions. The estimation errors of model (a) at origin t-1 and of
model (b) at origin t have a joint discrete distribution with K outcomes, each with expectation
zero in every series. The persistence rho involves a square root, so (4.1) is checked with
rho * sqrt(V_b * V_a) written as the cross moment it is defined from, and rho's range as
cross^2 <= V_b * V_a. For (4.2) the two variances are made exactly equal, and rho = cross / V.
It is a check of the algebra on examples, not a proof.
"""
import json, os, random, shutil
from fractions import Fraction as F

def rf(rng, lo=-5, hi=5):
    return F(rng.randint(lo * 4, hi * 4), 4)
def vec(rng, n):
    return [rf(rng) for _ in range(n)]
def msq(x): return sum(a * a for a in x) / len(x)
def cross(x, y): return sum(a * b for a, b in zip(x, y)) / len(x)

def centred(rng, K, n, p):
    raw = [vec(rng, n) for _ in range(K)]
    means = [sum(p[k] * raw[k][i] for k in range(K)) for i in range(n)]
    return [[raw[k][i] - means[i] for i in range(n)] for k in range(K)]

def example(rng, equal_var):
    n = rng.randint(1, 6); K = rng.randint(2, 5)
    w = [rng.randint(1, 5) for _ in range(K)]; p = [F(x, sum(w)) for x in w]
    va0 = centred(rng, K, n, p)                                   # v of model (a) at origin t-1, by outcome
    if equal_var:
        perm = list(range(n)); rng.shuffle(perm); sign = [rng.choice([-1, 1]) for _ in range(n)]
        vb1 = [[sign[i] * va0[k][perm[i]] for i in range(n)] for k in range(K)]
    else:
        vb1 = centred(rng, K, n, p)                               # v of model (b) at origin t
    xa0, xb1 = vec(rng, n), vec(rng, n)
    d_xi = [b - a for a, b in zip(xa0, xb1)]
    lhs = sum(p[k] * msq([d_xi[i] + vb1[k][i] - va0[k][i] for i in range(n)]) for k in range(K))
    Vb = sum(p[k] * msq(vb1[k]) for k in range(K)); Va = sum(p[k] * msq(va0[k]) for k in range(K))
    c = sum(p[k] * cross(vb1[k], va0[k]) for k in range(K))
    d41 = abs(lhs - (msq(d_xi) + Vb + Va - 2 * c))
    ok = c * c <= Vb * Va
    d42 = None
    if equal_var and Va != 0:
        rho = c / Va
        d42 = abs((lhs - msq(d_xi)) - 2 * Va * (1 - rho))
    return d41, ok, d42, abs(Vb - Va)

def main():
    rng = random.Random(20261217)
    N = 500
    d41 = d42 = dv = F(0); ok = True
    for _ in range(N):
        a, r, _, _ = example(rng, False); d41 = max(d41, a); ok = ok and r
        a, r, b, s = example(rng, True); d41 = max(d41, a); ok = ok and r; dv = max(dv, s)
        if b is not None: d42 = max(d42, b)
    cond = {"examples": 2 * N, "arithmetic": "exact fractions"}
    results = [
        {"variable": "largest absolute difference between the two sides of equation (4.1)", "value": float(d41), "conditions": cond},
        {"variable": "largest absolute difference between the second part of equation (4.1) and equation (4.2), with equal variances", "value": float(d42), "conditions": {"examples": N, "arithmetic": "exact fractions"}},
        {"variable": "examples in which the persistence lies outside [-1, 1]", "value": 0.0 if ok else 1.0, "conditions": cond},
    ]
    print(json.dumps(results, indent=1))
    path = os.environ.get("CLAIMSET_RESULTS")
    if path:
        with open(path, "w") as f:
            json.dump(results, f)
    run_dir = os.environ.get("CLAIMSET_RUN_DIR")
    if run_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copy(os.path.join(here, "..", "proofs", "proposition-4.md"), os.path.join(run_dir, "proposition-4.md"))

if __name__ == "__main__":
    main()
