import sys
sys.path.insert(0, "experiments/src")
from smt_search import solve

for n in [5, 6, 7]:
    for p in [3, 4]:
        for t in [1, 2, 3, 5, 7]:
            print(f"--- n={n} p={p} x_i={t}", flush=True)
            solve(n, p, fixed_x=[t] * n, timeout_ms=30000)
