"""Exact check of the algebra of Corollaries 6.1 to 6.5 (plan PL6; statements H10 to H14).

Random examples with exact fractions, built so that each corollary's condition holds exactly.
Expected MSE and expected MSRE are computed from their definitions, under a switch to model (b)
and under re-estimating model (a), and their differences are compared with each corollary.
Equal estimation variances are obtained by signed permutations of the series. Persistence and
kappa involve square roots only through products that reduce to V or to xi'xi under the
conditions, so they are computed exactly as ratios. It is a check of the algebra on examples,
not a proof.
"""
import json, os, random, shutil
from fractions import Fraction as F

def vec(rng, n): return [F(rng.randint(-20, 20), 4) for _ in range(n)]
def sub(x, y): return [a - b for a, b in zip(x, y)]
def add(x, y): return [a + b for a, b in zip(x, y)]
def dot(x, y): return sum(a * b for a, b in zip(x, y)) / len(x)

def centred(rng, K, n, p):
    raw = [vec(rng, n) for _ in range(K)]
    means = [sum(p[k] * raw[k][i] for k in range(K)) for i in range(n)]
    return [[raw[k][i] - means[i] for i in range(n)] for k in range(K)]

def sperm(rng, n):
    perm = list(range(n)); rng.shuffle(perm); sign = [rng.choice([-1, 1]) for _ in range(n)]
    return lambda x: [sign[i] * x[perm[i]] for i in range(n)]

def example(rng, case):
    K = rng.randint(2, 5)
    w = [rng.randint(1, 5) for _ in range(K)]; p = [F(x, sum(w)) for x in w]
    E = lambda f: sum(p[k] * f(k) for k in range(K))
    if case == 2:                      # equal variances and equal persistence
        h = rng.randint(1, 3); n = 2 * h
        x = centred(rng, K, h, p); P1, P2 = sperm(rng, h), sperm(rng, h)
        va0 = [x[k] + x[k] for k in range(K)]
        va1 = [P1(x[k]) + P2(x[k]) for k in range(K)]
        vb1 = [P2(x[k]) + P1(x[k]) for k in range(K)]
    else:
        n = rng.randint(1, 6)
        va0 = centred(rng, K, n, p)
        if case in (1, 5):             # equal variances
            P1, P2 = sperm(rng, n), sperm(rng, n)
            va1 = [P1(v) for v in va0]; vb1 = [P2(v) for v in va0]
        else:
            va1, vb1 = centred(rng, K, n, p), centred(rng, K, n, p)
    xa1 = vec(rng, n)
    xa0 = xa1 if case == 3 else vec(rng, n)
    xb1 = xa1 if case == 4 else (sperm(rng, n)(xa1) if case == 5 else vec(rng, n))
    noise = F(rng.randint(0, 40), 4)
    mse = lambda x, v: noise + E(lambda k: dot(add(x, v[k]), add(x, v[k])))
    def emsre(x1, v1):
        dx = sub(x1, xa0)
        return E(lambda k: dot(add(dx, sub(v1[k], va0[k])), add(dx, sub(v1[k], va0[k]))))
    d_mse = mse(xb1, vb1) - mse(xa1, va1)
    d_msre = emsre(xb1, vb1) - emsre(xa1, va1)
    g = sub(xb1, xa1); dxaa = sub(xa1, xa0)
    G, inter = dot(g, g), 2 * dot(dxaa, g)
    Vb = E(lambda k: dot(vb1[k], vb1[k])); Va = E(lambda k: dot(va1[k], va1[k])); V0 = E(lambda k: dot(va0[k], va0[k]))
    cab = E(lambda k: dot(vb1[k], va0[k])); caa = E(lambda k: dot(va1[k], va0[k]))
    cond = F(0); out = []
    if case in (1, 2, 5):
        cond = max(abs(Vb - Va), abs(Va - V0))
    if case == 1:
        e63 = F(0) if V0 == 0 else 2 * V0 * (caa / V0 - cab / V0)        # (6.4), rho = cross / V
        out = [abs(d_mse - (dot(xb1, xb1) - dot(xa1, xa1))), abs((d_msre - G - inter) - e63)]
    elif case == 2:
        cond = max(cond, abs(cab - caa))
        out = [abs(d_msre - (G + inter))]
    elif case == 3:
        out = [abs(d_msre - (G + Vb - Va - 2 * (cab - caa)))]
    elif case == 4:
        out = [abs(d_mse - (Vb - Va)), abs(d_msre - (Vb - Va - 2 * (cab - caa)))]
    elif case == 5:
        sa = dot(xa1, xa1)
        cond = max(cond, abs(dot(xb1, xb1) - sa))
        kappa = F(1) if sa == 0 else dot(xa1, xb1) / sa                 # sqrt(xi_a'xi_a * xi_b'xi_b) = xi_a'xi_a here
        out = [abs(d_mse), abs(G - 2 * sa * (1 - kappa)), F(0) if -1 <= kappa <= 1 else F(1)]
    return cond, out

def main():
    rng = random.Random(20261217)
    N = 500
    names = {
        1: ["Corollary 6.1: largest absolute difference between the change in expected MSE and the difference in misspecification",
            "Corollary 6.1: largest absolute difference between the estimation part of the change in expected MSRE and equation (6.4)"],
        2: ["Corollary 6.2: largest absolute difference between the change in expected MSRE and equation (6.2)"],
        3: ["Corollary 6.3: largest absolute difference between the change in expected MSRE and the gap plus equation (6.3)"],
        4: ["Corollary 6.4: largest absolute difference between the change in expected MSE and the difference in estimation variance",
            "Corollary 6.4: largest absolute difference between the change in expected MSRE and equation (6.3)"],
        5: ["Corollary 6.5: largest absolute change in expected MSE",
            "Corollary 6.5: largest absolute difference between the two sides of equation (6.5)",
            "Corollary 6.5: examples in which kappa lies outside [-1, 1]"],
    }
    results = []; worst_cond = F(0)
    for case in range(1, 6):
        m = [F(0)] * len(names[case])
        for _ in range(N):
            c, out = example(rng, case)
            worst_cond = max(worst_cond, c)
            m = [a + b if "examples in which" in nm else max(a, b) for a, b, nm in zip(m, out, names[case])]
        for nm, x in zip(names[case], m):
            results.append({"variable": nm, "value": float(x), "conditions": {"examples": N, "arithmetic": "exact fractions"}})
    results.append({"variable": "largest departure from a corollary's own condition in the examples built for it", "value": float(worst_cond), "conditions": {"examples": 5 * N, "arithmetic": "exact fractions"}})
    for r in results: print(r["value"], "|", r["variable"])
    path = os.environ.get("CLAIMSET_RESULTS")
    if path:
        with open(path, "w") as f:
            json.dump(results, f)
    run_dir = os.environ.get("CLAIMSET_RUN_DIR")
    if run_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copy(os.path.join(here, "..", "proofs", "corollaries-6.md"), os.path.join(run_dir, "corollaries-6.md"))

if __name__ == "__main__":
    main()
