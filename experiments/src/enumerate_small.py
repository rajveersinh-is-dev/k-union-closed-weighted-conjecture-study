"""Exhaustive enumeration of p-union-closed families for tiny n.

Families are bitmasks over the 2^n subsets of [n] (subset index = bitmask of the set).
This script validates the definitions and the SMT encoding on n<=4, where exhaustive
enumeration (2^(2^n) families) is feasible.
"""
from itertools import product
import sys


def subsets(n):
    return list(range(1 << n))


def bits(m):
    """indices of 1-bits of m"""
    out = []
    while m:
        b = m & -m
        out.append(b.bit_length() - 1)
        m ^= b
    return out


def popcount(m):
    return m.bit_count()


def union_of_family_inside(Fmask, A, n):
    """U_A = union of S in F with S subseteq A. Returns bitmask of the union."""
    u = 0
    for S in range(1 << n):
        if (Fmask >> S) & 1 and (S & ~A) == 0:
            u |= S
    return u


def is_p_union_closed(Fmask, n, p):
    for A in range(1 << n):
        if popcount(A) >= p:
            u = union_of_family_inside(Fmask, A, n)
            if not ((Fmask >> u) & 1):
                return False
    return True


def ground_union(Fmask, n):
    u = 0
    for S in range(1 << n):
        if (Fmask >> S) & 1:
            u |= S
    return u


def weight(S, x):
    w = 1
    for j in range(len(x)):
        if (S >> j) & 1:
            w *= x[j]
    return w


def D_i(Fmask, i, x, n):
    lhs = rhs = 0
    for S in range(1 << n):
        if (Fmask >> S) & 1:
            w = weight(S, x)
            if (S >> i) & 1:
                lhs += w
            else:
                rhs += w
    return lhs - x[i] * rhs


def find_counterexample(n, p, x):
    total = 1 << (1 << n)
    checked = 0
    for Fmask in range(total):
        if ground_union(Fmask, n) != (1 << n) - 1:
            continue
        if not is_p_union_closed(Fmask, n, p):
            continue
        checked += 1
        if all(D_i(Fmask, i, x, n) < 0 for i in range(n)):
            return Fmask, checked
    return None, checked


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    t = (1 << (n - 1)) - 1  # placeholder; we iterate p
    for p in range(2, n + 1):
        t = (1 << (p - 1)) - 1
        x = [t] * n
        ce, checked = find_counterexample(n, p, x)
        print(f"n={n} p={p} t={t} x={x}: p-union-closed families with full ground union = {checked}; counterexample={ce}")


if __name__ == "__main__":
    main()
