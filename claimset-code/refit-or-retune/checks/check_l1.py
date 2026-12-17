"""Exact check of the algebra of Lemma 1 (plan PL3; statements H4 and H5).

Random examples with exact fractions, built from the definitions: at each origin the point
forecast is mu_hat = mu - xi - v, with model (a) at origin t-1 and model (b) at origin t.
It is a check of the algebra on examples, not a proof.
"""
import json, os, random, shutil
from fractions import Fraction as F

def rf(rng, lo=-5, hi=5):
    return F(rng.randint(lo * 4, hi * 4), 4)
def vec(rng, n, lo=-5, hi=5):
    return [rf(rng, lo, hi) for _ in range(n)]
def sub(x, y): return [a - b for a, b in zip(x, y)]
def add(x, y): return [a + b for a, b in zip(x, y)]
def msq(x): return sum(a * a for a in x) / len(x)
def cross(x, y): return sum(a * b for a, b in zip(x, y)) / len(x)

def main():
    rng = random.Random(20261217)
    N = 500
    d_def = d31 = d32 = F(0)
    for _ in range(N):
        n = rng.randint(1, 6)
        mu0, mu1 = vec(rng, n, 0, 20), vec(rng, n, 0, 20)            # true structure from origins t-1 and t
        xa0, va0 = vec(rng, n), vec(rng, n)                          # model (a) at origin t-1
        xa1 = vec(rng, n)                                            # model (a) at origin t
        xb1, vb1 = vec(rng, n), vec(rng, n)                          # model (b) at origin t
        fa0 = sub(sub(mu0, xa0), va0); fb1 = sub(sub(mu1, xb1), vb1) # point forecasts
        d_mu = sub(mu1, mu0); d_f = sub(fb1, fa0)
        d_xi = sub(xb1, xa0); d_v = sub(vb1, va0)
        msr = msq(d_f)
        rev_err = sub(d_mu, d_f)
        d_def = max(d_def, max(abs(p - q) for p, q in zip(rev_err, add(d_xi, d_v))))
        msre = msq(rev_err)
        d31 = max(d31, abs(msr - (msq(d_mu) + msre - 2 * cross(d_mu, add(d_xi, d_v)))))
        d_xi_aa = sub(xa1, xa0)
        d32 = max(d32, max(abs(p - q) for p, q in zip(d_xi, add(d_xi_aa, sub(xb1, xa1)))))
    cond = {"examples": N, "arithmetic": "exact fractions"}
    results = [
        {"variable": "largest absolute difference between the revision error and the change in the misspecification and estimation errors", "value": float(d_def), "conditions": cond},
        {"variable": "largest absolute difference between the two sides of equation (3.1)", "value": float(d31), "conditions": cond},
        {"variable": "largest absolute difference between the two sides of equation (3.2)", "value": float(d32), "conditions": cond},
    ]
    # the illustration: revision of the forecasts = c times the revision of the true structure
    d_mu = [F(3), F(-4), F(5)]; m = msq(d_mu)
    for c in (F(0), F(1, 2), F(1), F(2)):
        d_f = [c * x for x in d_mu]
        results.append({"variable": "MSR divided by m in the illustration of Lemma 1", "value": float(msq(d_f) / m), "conditions": {"c": float(c)}})
        results.append({"variable": "MSRE divided by m in the illustration of Lemma 1", "value": float(msq(sub(d_mu, d_f)) / m), "conditions": {"c": float(c)}})
    print(json.dumps(results, indent=1))
    path = os.environ.get("CLAIMSET_RESULTS")
    if path:
        with open(path, "w") as f:
            json.dump(results, f)
    run_dir = os.environ.get("CLAIMSET_RUN_DIR")
    if run_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copy(os.path.join(here, "..", "proofs", "lemma-1.md"), os.path.join(run_dir, "lemma-1.md"))

if __name__ == "__main__":
    main()
