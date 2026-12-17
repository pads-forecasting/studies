"""Exact check of the algebra of Proposition 1 (plan PL1; statements H1 and H2).

Builds small discrete examples with exact fractions, from the definitions upwards:
true structure mu, population structure mu_a = mu - xi, point forecast mu_hat = mu_a - v,
observation y = mu + eta, forecast error e = y - mu_hat. It then compares both sides of
equations (1.1) and (1.2) and writes the largest absolute difference found.
It is a check of the algebra on examples, not a proof.
"""
import json, os, random, shutil
from fractions import Fraction as F
from itertools import product

def zero_mean(values, probs):
    m = sum(p * x for x, p in zip(values, probs))
    return [x - m for x in values]

def rand_frac(rng, lo=-5, hi=5):
    return F(rng.randint(lo * 4, hi * 4), 4)

def rand_probs(rng, k):
    w = [rng.randint(1, 5) for _ in range(k)]
    s = sum(w)
    return [F(x, s) for x in w]

def one_example(rng, n):
    mu = [rand_frac(rng, 0, 20) for _ in range(n)]
    xi = [rand_frac(rng) for _ in range(n)]
    # error of the true structure: per series, a discrete distribution with expectation zero
    eta = []
    for _ in range(n):
        k = rng.randint(2, 4)
        p = rand_probs(rng, k)
        eta.append((zero_mean([rand_frac(rng) for _ in range(k)], p), p))
    # estimation error: K outcomes of the whole vector, expectation zero in every series
    K = rng.randint(2, 4)
    pv = rand_probs(rng, K)
    raw = [[rand_frac(rng) for _ in range(n)] for _ in range(K)]
    means = [sum(pv[k] * raw[k][i] for k in range(K)) for i in range(n)]
    v = [[raw[k][i] - means[i] for i in range(n)] for k in range(K)]
    sigma2 = [sum(p * x * x for x, p in zip(*eta[i])) for i in range(n)]
    noise = sum(sigma2) / n
    d11 = F(0)
    lhs12 = F(0)
    for k in range(K):
        mu_a = [mu[i] - xi[i] for i in range(n)]          # population structure of the model
        mu_hat = [mu_a[i] - v[k][i] for i in range(n)]    # point forecast for this outcome of v
        # left-hand side of (1.1): expectation over the future values, given the forecast
        lhs = F(0)
        for i in range(n):
            vals, p = eta[i]
            lhs += sum(pj * (mu[i] + x - mu_hat[i]) ** 2 for x, pj in zip(vals, p))
        lhs /= n
        rhs = noise + sum((xi[i] + v[k][i]) ** 2 for i in range(n)) / n
        d11 = max(d11, abs(lhs - rhs))
        lhs12 += pv[k] * lhs
    est_var = sum(pv[k] * sum(x * x for x in v[k]) for k in range(K)) / n
    rhs12 = noise + sum(x * x for x in xi) / n + est_var
    return d11, abs(lhs12 - rhs12)

def main():
    rng = random.Random(20261217)
    examples = 500
    d11 = d12 = F(0)
    for _ in range(examples):
        a, b = one_example(rng, rng.randint(1, 5))
        d11, d12 = max(d11, a), max(d12, b)
    results = [
        {"variable": "largest absolute difference between the two sides of equation (1.1)", "value": float(d11),
         "conditions": {"examples": examples, "arithmetic": "exact fractions"}},
        {"variable": "largest absolute difference between the two sides of equation (1.2)", "value": float(d12),
         "conditions": {"examples": examples, "arithmetic": "exact fractions"}},
    ]
    print(json.dumps(results, indent=1))
    path = os.environ.get("CLAIMSET_RESULTS")
    if path:
        with open(path, "w") as f:
            json.dump(results, f)
    run_dir = os.environ.get("CLAIMSET_RUN_DIR")
    if run_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copy(os.path.join(here, "..", "proofs", "proposition-1.md"), os.path.join(run_dir, "proposition-1.md"))

if __name__ == "__main__":
    main()
