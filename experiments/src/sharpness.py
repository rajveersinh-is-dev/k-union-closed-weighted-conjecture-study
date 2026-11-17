import sys
sys.path.insert(0, "experiments/src")
from smt_search import solve

n = int(sys.argv[1]); p = int(sys.argv[2]); xval = int(sys.argv[3]); to = int(sys.argv[4])
solve(n, p, fixed_x=[xval] * n, timeout_ms=to)
