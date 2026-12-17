"""Exact check of the algebra of Lemma 2 (plan PL7; statements H15 and H16).

Random examples with exact fractions. The true structure and the misspecification and estimation
errors are drawn at both origins for models (a) and (b), the point forecasts are built from the
decomposition of the observation (mu_hat = mu - xi - v), and MSR and MSRE are computed from
their definitions. It is a check of the algebra on examples, not a proof.
"""
import json, os, random, shutil
from fractions import Fraction as F

def vec(rng, n): return [F(rng.randint(-20, 20), 4) for _ in range(n)]
def sub(x, y): return [a - b for a, b in zip(x, y)]
def add(x, y): return [a + b for a, b in zip(x, y)]
def dot(x, y): return sum(a * b for a, b in zip(x, y)) / len(x)

def example(rng):
    n = rng.randint(1, 6)
    mu0, mu1 = vec(rng, n), vec(rng, n)                      # true structure for target t+h at origins t-1, t
    fa0 = sub(mu0, add(vec(rng, n), vec(rng, n)))            # forecast of (a) at t-1
    fa1 = sub(mu1, add(vec(rng, n), vec(rng, n)))            # forecast of (a) at t
    fb1 = sub(mu1, add(vec(rng, n), vec(rng, n)))            # forecast of (b) at t
    d_mu = sub(mu1, mu0)
    rev_ab, rev_aa = sub(fb1, fa0), sub(fa1, fa0)
    msr_ab, msr_aa = dot(rev_ab, rev_ab), dot(rev_aa, rev_aa)
    re_ab, re_aa = sub(d_mu, rev_ab), sub(d_mu, rev_aa)
    msre_ab, msre_aa = dot(re_ab, re_ab), dot(re_aa, re_aa)
    dist = sub(fa1, fb1)
    d3 = max(abs(x - y) for x, y in zip(rev_ab, sub(rev_aa, dist)))
    d1 = abs(msre_ab - (msre_aa + dot(dist, dist) + 2 * dot(re_aa, dist)))
    d2 = abs(msr_ab - (msr_aa + dot(dist, dist) - 2 * dot(rev_aa, dist)))
    return d1, d2, d3

def main():
    rng = random.Random(20261217)
    N = 1000
    m = [F(0)] * 3
    for _ in range(N):
        m = [max(a, b) for a, b in zip(m, example(rng))]
    cond = {"examples": N, "arithmetic": "exact fractions"}
    names = ["largest absolute difference between the two sides of equation (L2.1)",
             "largest absolute difference between the two sides of equation (L2.2)",
             "largest absolute difference between the two sides of equation (L2.3)"]
    results = [{"variable": v, "value": float(x), "conditions": cond} for v, x in zip(names, m)]
    print(json.dumps(results, indent=1))
    path = os.environ.get("CLAIMSET_RESULTS")
    if path:
        with open(path, "w") as f:
            json.dump(results, f)
    run_dir = os.environ.get("CLAIMSET_RUN_DIR")
    if run_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copy(os.path.join(here, "..", "proofs", "lemma-2.md"), os.path.join(run_dir, "lemma-2.md"))

if __name__ == "__main__":
    main()
