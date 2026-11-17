# Experiments (supporting evidence only)

These scripts explore finite instances. They do **not** prove the general conjecture.

## `src/enumerate_small.py`
Exhaustively enumerates all $p$-union-closed families on $[n]$ for tiny $n$ (feasible for $n\le4$),
checks $\bigcup\mathcal F=[n]$, and tests for a counterexample at a fixed integer weight vector.
Run: `python experiments/src/enumerate_small.py 4`.

## `src/smt_search.py`
Z3 model: Boolean membership bits $y_S$, reals $x_i\ge t$, closure constraints
$U_A\in\mathcal F$ for $|A|\ge p$, full ground union, and the violation
$\bigwedge_i (L_i-R_i<0)$ (using Lemma 1, the sign of $D_i$ is the sign of $L_i-R_i$).
Run: `python experiments/src/smt_search.py 5 3 fixed 180000`
(`fixed` sets all $x_i=2^{p-1}-1$; omit for free reals, which timed out).

## `src/sharpness.py`
Runs the fixed-weight search at a chosen common weight.
Run: `python experiments/src/sharpness.py 5 3 1 180000`.

## `src/random_search.py`
Randomly generates $p$-union-closed families by iterating the closure operator and samples
weights to hunt for counterexamples; heuristic only.
Run: `python experiments/src/random_search.py 5 3 3000`.

## `src/threshold_probe.py`
Batch fixed-weight probes (superseded by focused runs for the final numbers).

## `tests/`
Reserved for regression checks of the enumerator on hand-verified tiny families.
