"""Exact check of the algebra of Proposition 7 and Corollary 7.1 (plan PL8; statements H17, H18).

Random examples with exact fractions. Each observation contributes a pair of vectors (one for
model (a), one for model (b)) drawn from the same joint discrete distribution with expectation
zero, independently across observations. The estimation errors are the averages of the
contributions over m_{t-1} and m_t = m_{t-1} + 1 observations, and all moments are computed
exactly over every combination of outcomes. Correlations involve square roots, so (7.3) is
checked as cross^2 * m_t = m_{t-1} * V * V with a positive cross moment, and (7.4) as the
equality of the two cross moments it implies together with (7.1). It is a check of the algebra
on examples, not a proof.
"""
import itertools, json, os, random, shutil
from fractions import Fraction as F

def dot(x, y): return sum(a * b for a, b in zip(x, y)) / len(x)

def example(rng):
    n = rng.randint(1, 4); K = rng.randint(2, 3); m1 = rng.randint(2, 4); m0 = m1 - 1
    w = [rng.randint(1, 4) for _ in range(K)]; p = [F(x, sum(w)) for x in w]
    def centred():
        raw = [[F(rng.randint(-12, 12), 4) for _ in range(n)] for _ in range(K)]
        mean = [sum(p[k] * raw[k][i] for k in range(K)) for i in range(n)]
        return [[raw[k][i] - mean[i] for i in range(n)] for k in range(K)]
    ca, cb = centred(), centred()                       # contributions of one observation, by outcome
    avg = lambda c, ks: [sum(c[k][i] for k in ks) / len(ks) for i in range(n)]
    mom = dict.fromkeys(["Va1", "Va0", "Vb1", "aa", "ab10", "ab11", "dist"], F(0))
    for ks in itertools.product(range(K), repeat=m1):
        pr = F(1)
        for k in ks: pr *= p[k]
        a1, a0, b1 = avg(ca, ks), avg(ca, ks[:m0]), avg(cb, ks)
        d = [x - y for x, y in zip(b1, a1)]
        for key, val in (("Va1", dot(a1, a1)), ("Va0", dot(a0, a0)), ("Vb1", dot(b1, b1)), ("aa", dot(a1, a0)),
                         ("ab10", dot(b1, a0)), ("ab11", dot(b1, a1)), ("dist", dot(d, d))):
            mom[key] += pr * val
    Va1, Va0, Vb1 = mom["Va1"], mom["Va0"], mom["Vb1"]
    d71 = abs(Va0 * m0 - Va1 * m1)
    d73 = abs(mom["aa"] ** 2 * m1 - m0 * Va1 * Va0) + (0 if mom["aa"] > 0 or Va1 == 0 else 1)
    d74 = abs(mom["ab10"] - mom["ab11"])                 # with (7.1), this is rho_ab = sqrt(m0/m1) * c
    c_out = mom["ab11"] ** 2 > Va1 * Vb1
    est_aa = Va1 + Va0 - 2 * mom["aa"]                   # estimation part of (4.1), model (a) at both origins
    est_ab = Vb1 + Va0 - 2 * mom["ab10"]                 # the same under a switch to (b)
    d_re = abs(est_aa - Va1 / m0)
    d76a = abs((est_ab - est_aa) - (Vb1 + Va1 - 2 * mom["ab11"]))
    d76b = abs((Vb1 + Va1 - 2 * mom["ab11"]) - mom["dist"])
    return [d71, d73, d74, d_re, d76a, d76b], c_out, mom["dist"] < 0

def main():
    rng = random.Random(20261217)
    N = 500
    m = [F(0)] * 6; out = neg = 0
    for _ in range(N):
        d, c, g = example(rng)
        m = [max(a, b) for a, b in zip(m, d)]; out += c; neg += g
    cond = {"examples": N, "arithmetic": "exact fractions"}
    names = ["largest absolute difference between the two sides of equation (7.1), each multiplied by the number of observations at origin t-1",
             "largest departure from equation (7.3), checked in squares",
             "largest absolute difference between the cross moments that equation (7.4) makes equal",
             "Corollary 7.1: largest absolute difference between the estimation part under re-estimating and the estimation variance divided by the number of observations at origin t-1",
             "Corollary 7.1: largest absolute difference between the change in the estimation part under re-tuning and the left-hand side of equation (7.6)",
             "Corollary 7.1: largest absolute difference between the two sides of equation (7.6)"]
    results = [{"variable": v, "value": float(x), "conditions": cond} for v, x in zip(names, m)]
    results.append({"variable": "examples in which the correlation c lies outside [-1, 1]", "value": float(out), "conditions": cond})
    results.append({"variable": "Corollary 7.1: examples in which equation (7.6) is negative", "value": float(neg), "conditions": cond})
    for r in results: print(r["value"], "|", r["variable"])
    path = os.environ.get("CLAIMSET_RESULTS")
    if path:
        with open(path, "w") as f:
            json.dump(results, f)
    run_dir = os.environ.get("CLAIMSET_RUN_DIR")
    if run_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copy(os.path.join(here, "..", "proofs", "proposition-7.md"), os.path.join(run_dir, "proposition-7.md"))

if __name__ == "__main__":
    main()
