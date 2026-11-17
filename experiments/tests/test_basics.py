"""Regression checks for the finite scripts (software correctness only).

Run with:  python -m pytest experiments/tests/test_basics.py -q
(or just `python experiments/tests/test_basics.py`).
"""
import sys
import os
import random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from enumerate_small import (is_p_union_closed, ground_union, D_i,
                             union_of_family_inside)
from random_search import closure, G_i


def test_closure_is_p_union_closed():
    for n in range(2, 6):
        for p in range(2, n + 1):
            random.seed(n * 100 + p)
            for _ in range(20):
                seeds = {random.randrange(1 << n) for _ in range(5)}
                seeds.add((1 << n) - 1)
                F = closure(seeds, n, p)
                mask = sum(1 << S for S in F)
                assert is_p_union_closed(mask, n, p)


def test_ground_union_for_closed_family():
    for n in range(2, 5):
        F = closure({(1 << n) - 1} | set(range(n)), n, 2)
        mask = sum(1 << S for S in F)
        assert ground_union(mask, n) == (1 << n) - 1


def test_sign_identity_numerically():
    """Lemma 1: D_i = x_i * (L_i - R_i), checked on random families."""
    for n in range(2, 6):
        for trial in range(20):
            F = closure({(1 << n) - 1} | {1 << j for j in range(n)}, n, 2)
            x = [1 + random.random() * 5 for _ in range(n)]
            mask = sum(1 << S for S in F)
            for i in range(n):
                d = D_i(mask, i, x, n)
                g = G_i(F, i, x, n)
                assert abs(d - x[i] * g) < 1e-9 * max(1, abs(d))


def test_empty_family_not_full_union():
    assert ground_union(0, 3) == 0


if __name__ == "__main__":
    for name, fn in sorted(list(globals().items())):
        if name.startswith("test_") and callable(fn):
            fn()
            print("PASS", name)
