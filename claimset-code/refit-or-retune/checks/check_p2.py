"""Exact check of the algebra of Proposition 2 (plan PL2; statement H3).

Random examples with exact fractions, built from the definitions: point forecast
mu_hat = mu - xi - v for each model. kappa involves a square root, so the equations are
checked in the equivalent form with kappa * s_a * s_b written as the cross product it is
defined from, and kappa's range is checked as cross^2 <= s_a^2 * s_b^2.
It is a check of the algebra on examples, not a proof.
"""
import json, os, random, shutil
from fractions import Fraction as F

def rf(rng, lo=-5, hi=5):
    return F(rng.randint(lo * 4, hi * 4), 4)

def msq(x):
    return sum(a * a for a in x) / len(x)

def cross(x, y):
    return sum(a * b for a, b in zip(x, y)) / len(x)

def example(rng, n, equal_mse, population):
    mu = [rf(rng, 0, 20) for _ in range(n)]
    xa = [rf(rng) for _ in range(n)]
    va = [F(0)] * n if population else [rf(rng) for _ in range(n)]
    da = [x + v for x, v in zip(xa, va)]                     # xi + v of model (a)
    if equal_mse:
        # errors of model (b): those of (a) permuted with random signs, so the same mean square
        perm = list(range(n)); rng.shuffle(perm)
        db = [da[p] * rng.choice([-1, 1]) for p in perm]
    else:
        db = [rf(rng) for _ in range(n)]
    xb = db if population else [rf(rng) for _ in range(n)]
    vb = [d - x for d, x in zip(db, xb)]
    ma = [m - x - v for m, x, v in zip(mu, xa, va)]          # point forecast (population structure if v = 0)
    mb = [m - x - v for m, x, v in zip(mu, xb, vb)]
    dist = msq([p - q for p, q in zip(ma, mb)])
    sa2, sb2, c = msq(da), msq(db), cross(da, db)
    d21 = abs(dist - (sa2 + sb2 - 2 * c))
    range_ok = c * c <= sa2 * sb2
    d22 = abs(dist - (2 * sa2 - 2 * c)) if equal_mse else None
    return d21, range_ok, d22, abs(sa2 - sb2) if equal_mse else None

def main():
    rng = random.Random(20261217)
    N = 500
    d21 = d22 = dpop = ds = F(0); ok = True
    for _ in range(N):
        a, r, _, _ = example(rng, rng.randint(1, 6), False, False); d21 = max(d21, a); ok = ok and r
        a, r, b, s = example(rng, rng.randint(1, 6), True, False); d21 = max(d21, a); d22 = max(d22, b); ds = max(ds, s); ok = ok and r
        a, r, b, s = example(rng, rng.randint(1, 6), True, True); dpop = max(dpop, a, b); ok = ok and r
    # the example of the proposition
    truth = [F(100), F(100)]; A = [F(110), F(100)]
    ex = {}
    for name, B in (("different series", [F(100), F(110)]), ("opposite", [F(90), F(100)]), ("identical", [F(110), F(100)])):
        da = [t - f for t, f in zip(truth, A)]; db = [t - f for t, f in zip(truth, B)]
        ex[name] = (msq([p - q for p, q in zip(A, B)]), cross(da, db) / msq(da), msq(da), msq(db))
    cond = {"examples": 3 * N, "arithmetic": "exact fractions"}
    results = [
        {"variable": "largest absolute difference between the two sides of equation (2.1)", "value": float(d21), "conditions": cond},
        {"variable": "largest absolute difference between the two sides of equation (2.2)", "value": float(d22), "conditions": cond},
        {"variable": "largest absolute difference between the two sides of equations (2.1) and (2.2) for population structures", "value": float(dpop), "conditions": cond},
        {"variable": "examples in which kappa lies outside [-1, 1]", "value": 0.0 if ok else 1.0, "conditions": cond},
    ]
    for name, (dist, kappa, sa2, sb2) in ex.items():
        results.append({"variable": "mean squared distance in the example of Proposition 2", "value": float(dist), "conditions": {"model (b)": name}})
        results.append({"variable": "kappa in the example of Proposition 2", "value": float(kappa), "conditions": {"model (b)": name}})
        results.append({"variable": "s squared of model (b) in the example of Proposition 2", "value": float(sb2), "conditions": {"model (b)": name}})
    print(json.dumps(results, indent=1))
    path = os.environ.get("CLAIMSET_RESULTS")
    if path:
        with open(path, "w") as f:
            json.dump(results, f)
    run_dir = os.environ.get("CLAIMSET_RUN_DIR")
    if run_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copy(os.path.join(here, "..", "proofs", "proposition-2.md"), os.path.join(run_dir, "proposition-2.md"))

if __name__ == "__main__":
    main()
