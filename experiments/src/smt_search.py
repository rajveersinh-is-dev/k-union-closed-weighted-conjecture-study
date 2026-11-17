r"""Z3 search for a counterexample to Conjecture C(n,p,t).

By the identity
    D_i = x_i * sum_{T subseteq [n]\{i}} w(T) * (1[T+{i} in F] - 1[T in F]),
the sign of D_i does not depend on x_i. We search for F (Boolean membership bits)
and reals x_i >= t = 2^(p-1)-1 with D_i < 0 for every i, subject to F being
p-union-closed and having full ground union.
"""
import sys
import z3


def solve(n, p, fixed_x=None, timeout_ms=120000):
    t = (1 << (p - 1)) - 1
    s = z3.Solver()
    s.set(timeout=timeout_ms)

    # membership bits
    y = [z3.Bool(f"y_{S}") for S in range(1 << n)]
    x = [z3.Real(f"x_{i}") for i in range(n)]
    if fixed_x is None:
        for xi in x:
            s.add(xi >= t)
    else:
        for xi, v in zip(x, fixed_x):
            s.add(xi == v)

    # monomial w(S) = prod_{j in S} x_j
    def w(S):
        r = z3.RealVal(1)
        for j in range(n):
            if (S >> j) & 1:
                r = r * x[j]
        return r

    # ground union = [n]
    for i in range(n):
        s.add(z3.Or([y[S] for S in range(1 << n) if (S >> i) & 1]))

    # p-union-closed: for each A with |A| >= p, U_A in F.
    for A in range(1 << n):
        if A.bit_count() < p:
            continue
        # covered_i = OR over S subseteq A with i in S of y_S
        covered = {}
        for i in range(n):
            if (A >> i) & 1:
                covered[i] = z3.Or([y[S] for S in range(1 << n)
                                    if (S & ~A) == 0 and ((S >> i) & 1)])
        subsetsA = [T for T in range(1 << n) if (T & ~A) == 0]
        for T in subsetsA:
            Tb = {j for j in range(n) if (T >> j) & 1}
            cond = [covered[i] for i in Tb]
            cond += [z3.Not(covered[i]) for i in range(n) if (A >> i) & 1 and i not in Tb]
            s.add(z3.Implies(z3.And(cond), y[T]))

    # violation: G_i < 0 for all i
    for i in range(n):
        terms = []
        for T in range(1 << n):
            if (T >> i) & 1:
                continue
            Ti = T | (1 << i)
            coef = z3.If(y[Ti], z3.RealVal(1), z3.RealVal(0)) - z3.If(y[T], z3.RealVal(1), z3.RealVal(0))
            if isinstance(coef, z3.ArithRef) or not (isinstance(coef, z3.IntNumRef) and coef.as_long() == 0):
                terms.append(coef * w(T))
        s.add(z3.Sum(terms) < 0)

    res = s.check()
    if res == z3.sat:
        m = s.model()
        Fmask = sum((1 << S) for S in range(1 << n) if z3.is_true(m.eval(y[S])))
        xv = [float(m.eval(xi).as_decimal(12).rstrip('?')) if m.eval(xi).is_real() else float(m.eval(xi).as_long()) for xi in x]
        print(f"SAT n={n} p={p}")
        print("F subsets:", [S for S in range(1 << n) if (Fmask >> S) & 1])
        print("x =", xv)
        return Fmask, xv
    elif res == z3.unsat:
        print(f"UNSAT n={n} p={p} (no counterexample)")
        return None, None
    else:
        print(f"UNKNOWN n={n} p={p}: {s.reason_unknown()}")
        return None, None


if __name__ == "__main__":
    n = int(sys.argv[1])
    p = int(sys.argv[2])
    fixed = None
    if len(sys.argv) > 3 and sys.argv[3] == "fixed":
        t = (1 << (p - 1)) - 1
        fixed = [t] * n
    solve(n, p, fixed_x=fixed, timeout_ms=int(sys.argv[4]) if len(sys.argv) > 4 else 120000)
