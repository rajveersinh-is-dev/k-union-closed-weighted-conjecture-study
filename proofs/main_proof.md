# Main proof file — status: PARTIAL (conjecture unresolved)

This file deliberately does **not** claim a proof of the target conjecture. It records the
strongest statements actually established.

## Theorem A (proved): reformulations and structural constraints

For every finite ground set $\iota$, every family $\mathcal F\subseteq2^\iota$, weights
$x_i>0$ and $i\in\iota$ (notation in `lemmas.md`):

1. $D_i=x_i(L_i-R_i)$; the sign of $D_i$ is independent of $x_i$.  *(Lemma 1; Lean file provided, build status in `results/verification_report.md`.)*
2. $D_i\ge0\iff\mathbb P(i\in\mathcal R\mid\mathcal R\in\mathcal F)\ge x_i/(1+x_i)$
   for the product-random subset $\mathcal R$.  *(Lemma 2.)*
3. If $\mathcal F$ is $p$-union-closed and $M\notin\mathcal F$, $|M|\ge p$, then
   $U_M\subsetneq M$, $U_M\in\mathcal F$, every $\mathcal F$-subset of $M$ lies in $U_M$,
   and at most one co-atom of $M$ belongs to $\mathcal F$.  *(Lemma 3.)*

## Theorem B (proved, attributed): known sufficient regimes

1. If $[n]\in\mathcal F$ and $x_i\ge n-1$ for all $i$, then the conjecture holds. In particular
   it holds whenever $p\ge1+\lceil\log_2 n\rceil$.  *(Lemma 4 — Choice1979, MO 511338.)*
2. If $[n]\in\mathcal F$ and $x_i\ge2^{n-1}$ for all $i$, then the conjecture holds for every
   family.  *(Lemma 5 — Phan, MO 481791.)*

## What remains unresolved

The conjecture for $p < 1+\lceil\log_2 n\rceil$ (e.g. $p=3$, $n\ge5$) at the threshold
$x_i\ge2^{p-1}-1$, and more ambitiously at the natural threshold $x_i\ge1$. No proof or
counterexample was found. Computational results in `experiments/` are supporting evidence
only and do not establish the general statement.

## Attempts that failed (preserved for honesty)

* **Naive maximal-missing-set bound with $|R_k|\le2^{p-1}-1$.** False: the family
  $\mathcal F=2^{[n-1]}\cup\{[n]\}$ is $p$-union-closed for every $p\le n$ and has
  $|R_n|=2^{n-1}-1$, arbitrarily larger than $2^{p-1}-1$.
* **Global linear-combination certificate with weights $\alpha_i=1/x_i$.** Fails: for the same
  family at $p=3,n=5$ there is no positive vector $\alpha$ with
  $\alpha(M)\le 3\,\alpha([n]\setminus M)$ for all missing $M$, yet the conjecture holds
  (witness $i\le n-1$). The statement is essentially "there exists a good $i$", not a global
  averaging statement, so symmetric certificates are too weak.
* **Direct nonlinear SMT for general real $x$.** Z3 timed out at $n=5$ with free reals;
  fixed-$x$ instances were decidable. Not a mathematical obstruction, only a tool limit.
