r"""Randomized counterexample hunt for Conjecture C(n,p,t).

Probabilistic reformulation (exact):  let p_j = x_j/(1+x_j). Then
  D_i >= 0  <=>  P(i in R | R in F) >= p_i
where R is the random subset with P(R=S) = prod_{j in S} p_j prod_{j notin S}(1-p_j).
Threshold x_i >= 2^(p-1)-1 means p_i >= 1 - 2^{-(p-1)}.

We generate random p-union-closed families (iterate the closure operator) and sample
x_i >= t, then look for a family all of whose G_i are negative.
"""
import random
import itertools
import math


def closure(F, n, p):
    F = set(F)
    while True:
        new = set()
        for A in range(1 << n):
            if A.bit_count() < p:
                continue
            u = 0
            for S in F:
                if (S & ~A) == 0:
                    u |= S
            if u not in F:
                new.add(u)
        if not new:
            return F
        F |= new


def G_i(F, i, x, n):
    tot = 0.0
    for T in range(1 << n):
        if (T >> i) & 1:
            continue
        Ti = T | (1 << i)
        a = 1.0 if Ti in F else 0.0
        b = 1.0 if T in F else 0.0
        coef = a - b
        if coef:
            w = 1.0
            for j in range(n):
                if (T >> j) & 1:
                    w *= x[j]
            tot += coef * w
    return tot


def random_family(n, p, seed_count):
    allsets = list(range(1 << n))
    F = {allsets[-1]}  # [n] in F
    for _ in range(seed_count):
        k = random.randint(0, n)
        S = 0
        for j in random.sample(range(n), k):
            S |= 1 << j
        F.add(S)
    return closure(F, n, p)


def hunt(n, p, trials=2000):
    t = (1 << (p - 1)) - 1
    best = None
    for it in range(trials):
        F = random_family(n, p, random.randint(1, n + 2))
        # sample x: mix of near-threshold, powers, and log-uniform
        for rep in range(30):
            x = []
            for j in range(n):
                mode = random.random()
                if mode < 0.5:
                    x.append(t + random.random() * 2)
                elif mode < 0.8:
                    x.append(t * (1 + random.random() * 5))
                else:
                    x.append(math.exp(math.log(t) + random.random() * 6))
            gs = [G_i(F, i, x, n) for i in range(n)]
            # scale-invariant score: normalized violation
            score = max(gs) / (sum(abs(g) for g in gs) + 1e-12)
            if best is None or score < best[0]:
                best = (score, set(F), list(x), gs)
                if all(g < 0 for g in gs):
                    print("COUNTEREXAMPLE FOUND", n, p)
                    print("F =", sorted(F))
                    print("x =", x)
                    return True
    print(f"n={n} p={p}: no counterexample; best score {best[0]:.4f}, gs={[round(g,3) for g in best[3]]}, x={[round(v,2) for v in best[2]]}")
    return False


if __name__ == "__main__":
    import sys
    n = int(sys.argv[1])
    p = int(sys.argv[2])
    trials = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    hunt(n, p, trials)
