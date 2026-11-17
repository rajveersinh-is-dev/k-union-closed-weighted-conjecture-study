# Verification report

## Tools actually used

* Python 3.14.6 (`z3` 4.x, `sympy`, `networkx`, `numpy`).
* Z3 via `z3-solver`; OR-Tools available but not needed in the final runs.
* Lean 4.36.0 + mathlib (v4.36.0 pin) for the sign identity.

## Commands and outcomes

| command | outcome | what it establishes |
|---|---|---|
| `python experiments/src/enumerate_small.py 4` | n=4: p=2 (2527 fam.), p=3 (5745), p=4 (32768) all with no counterexample at $x=t$ | exhaustive check of $n=4$ (finite statement) |
| `python experiments/src/smt_search.py 5 3 fixed 180000` | UNSAT | no counterexample to $C(5,3)$ with all $x_i=3$ |
| `python experiments/src/sharpness.py 5 3 2 180000` | UNSAT | no counterexample with $x_i=2$ |
| `python experiments/src/sharpness.py 5 3 1 180000` | UNSAT | no counterexample with $x_i=1$ |
| `python experiments/src/sharpness.py 6 3 1 600000` | UNSAT | no counterexample to $C(6,3)$ with $x_i=1$ |
| `python experiments/src/random_search.py 5 3 3000` (+ n=6,p=3,4) | no counterexample in ~3000 random families × 30 weight samples each | heuristic evidence only |
| `python experiments/tests/test_basics.py` | 4/4 PASS | software correctness of the enumerator and a numeric check of Lemma 1 (not a proof of the conjecture) |
| `cd formalization && lake build Mathlib.Data.Fintype.Sets Mathlib.Data.Finset.Basic Mathlib.Data.Finset.Powerset Mathlib.Algebra.BigOperators.Ring.Finset Mathlib.Basic.Real.Basic Mathlib.Tactic.Ring` | Build completed successfully (1940 jobs) | compiled the needed mathlib dependencies |
| `cd formalization && lake env lean Conjecture.lean` | **clean exit, no errors/warnings** | machine check of the sign identity (Lemma 1) |

## Limitations

* Fixed-$x$ UNSAT results do **not** prove the conjecture for arbitrary real $x_i\ge t$;
  the free-real SMT query (`smt_search.py 5 3 none`) timed out after 120 s.
* Z3 is trusted as a sound SMT solver; UNSAT is a machine-generated proof of the encoded
  *finite* Boolean/LIA formula, not of the universal conjecture over all $n$ and all $x$.
* Randomized search is heuristic; absence of a counterexample proves nothing.
* No LaTeX toolchain: the manuscript is Markdown, not a compiled PDF.

## Lean status

The Lean file `formalization/Conjecture.lean` proves `weighted_identity` by a
`Finset.sum_bij` reindexing of the $S\ni i$ terms via $S\mapsto S\setminus\{i\}$, identifies
the $i\notin S$ slice with a filtered powerset by extensionality, and closes with `ring`.
It compiles with no errors or warnings. This is a genuine machine check of Lemma 1.
Earlier drafts failed (wrong `sum_bij` argument order, `in` vs `∈` notation, a surjectivity
argument using a non-surjective codomain); they were repaired, not concealed. Mathlib had to be
fetched (9117 cache files); the full `import Mathlib` build was abandoned in favour of targeted
imports (1940 jobs).
