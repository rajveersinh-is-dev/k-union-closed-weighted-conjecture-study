# On the weighted inequality for $k$-union-closed families: reformulations, structural lemmas, and computational evidence

**Status note.** This manuscript reports a *partial investigation*. The conjecture studied is
open; it is neither proved nor disproved here.

## Abstract

Phan (MathOverflow, 2026) conjectured that if $\mathcal F\subseteq2^{[n]}$ is $p$-union-closed
($\bigcup\{S\in\mathcal F:S\subseteq A\}\in\mathcal F$ for all $|A|\ge p$), $\bigcup\mathcal F=[n]$,
and $x_i\ge2^{p-1}-1$, then some $i$ satisfies
$\sum_{S\in\mathcal F,i\in S}\prod_{j\in S}x_j\ge x_i\sum_{S\in\mathcal F,i\notin S}\prod_{j\in S}x_j$.
For $p=2$ and $x_i\equiv1$ this is Frankl's union-closed sets conjecture. We prove three
structural lemmas: the sign of the $i$-th inequality is independent of $x_i$ and equals a
boundary difference $L_i-R_i$; the inequality is equivalent to a positive-correlation
statement for a product-random subset; and large missing sets of a $p$-union-closed family have
at most one co-atom in $\mathcal F$. We reproduce, with full proofs and attribution, the known
regimes $x_i\ge n-1$ and $x_i\ge2^{n-1}$. Exhaustive enumeration for $n=4$ and Z3 certificates
for $(n,p)=(5,3),(6,3)$ show no counterexample at small $x$, and indicate that the conjectured
threshold $2^{p-1}-1$ is not attained for small $n$. The general conjecture remains open.

## 1. Introduction

Union-closed families and Frankl's conjecture; the weighted strengthening of Phan (2024); the
$k$-union-closed generalization and threshold problem of Phan (2026); known partial regimes;
the gap at small $p$.

## 2. Preliminaries

Notation as in `proofs/definitions.md`: $[n]$, $p$-union-closed, $U_A$, $w(S)$, $D_i$, $L_i$, $R_i$,
missing sets $\mathcal M=2^{[n]}\setminus\mathcal F$, maximal missing sets
$\mathcal R=\{R\in\mathcal M:\forall k\notin R,\ R\cup\{k\}\in\mathcal F\}$.

Conventions: empty product $=1$; $x_i>0$ throughout; $\mathbf1$ denotes an indicator.

## 3. Main results (all proved)

**Theorem 1.** $D_i=x_i(L_i-R_i)$ for all $i$; hence $\operatorname{sgn}D_i$ is independent of $x_i$.

*Proof.* See `proofs/lemmas.md`, Lemma 1. The identity is also machine-checked in Lean 4
(`formalization/Conjecture.lean`, compiles cleanly with mathlib v4.36.0) via an independent
filtered-powerset reindexing argument. $\square$

**Theorem 2.** With $q_i=x_i/(1+x_i)$ and $\mathcal R$ the $q$-product-random subset,
$D_i\ge0\iff\mathbb P(i\in\mathcal R\mid\mathcal R\in\mathcal F)\ge q_i$.

*Proof.* Lemma 2. $\square$

**Theorem 3.** If $\mathcal F$ is $p$-union-closed, $M\notin\mathcal F$, $|M|\ge p$, then
$U_M\in\mathcal F$, $U_M\subsetneq M$, every $\mathcal F$-subset of $M$ lies in $U_M$, and at most
one co-atom $M\setminus\{k\}$ lies in $\mathcal F$.

*Proof.* Lemma 3. $\square$

**Theorem 4 (Phan; Choice1979).** If $[n]\in\mathcal F$ and $x_i\ge n-1$, the conjecture holds;
consequently it holds for $p\ge1+\lceil\log_2 n\rceil$ at threshold $2^{p-1}-1$. If
$x_i\ge2^{n-1}$, it holds for every family with $[n]\in\mathcal F$.

*Proof.* Lemmas 4 and 5. $\square$

## 4. Computational investigation

Exhaustive enumeration of all $p$-union-closed families on $[4]$ at $x_i=2^{p-1}-1$ found no
counterexample (2527, 5745, 32768 families for $p=2,3,4$ with full ground union). Z3 encoding
the $p$-union-closedness constraints together with $\bigwedge_i(L_i<R_i)$ returned UNSAT for
$(n,p,x)=(5,3,3),(5,3,2),(5,3,1),(6,3,1)$. Randomized search over $p$-union-closed families and
weights up to $x\sim e^{6}t$ found no counterexample. For free real $x_i$ Z3 timed out; the
small-case results are therefore statements about fixed weights, not the full conjecture.
The data suggest the threshold $2^{p-1}-1$ is not sharp for small $n$, but this is computational
evidence only.

## 5. Relationship to prior work

Conjecture and large-$p$ / large-$x$ regimes are due to Phan and Choice1979 (MO 481791, 511338).
The three structural lemmas appear to be new reformulations in this literature (cautious claim:
the search did not find prior statements), but are elementary and are not presented as a
research-level contribution. Frankl-constant results (Gilmer and successors) concern the
unweighted $p=2$ problem and are not used.

## 6. Limitations and open questions

The conjecture for $p<1+\lceil\log_2 n\rceil$ is open. In particular: is $C(n,3)$ true for all
$n$ at $x_i\ge3$? Is the optimal threshold actually $1$ for all $p$ when $n$ is small? Can the
co-atom bound (Theorem 3) combine with the maximal-missing-set argument to improve the threshold
below $2^{p-1}-1$? We were unable to prove any of these.

## 7. Reproducibility

See `results/verification_report.md` for exact commands and outcomes; `experiments/src/` for
source; `formalization/` for the Lean file.

## References

1. V. Phan, MathOverflow 481791 (2024). https://mathoverflow.net/questions/481791
2. V. Phan, MathOverflow 511338 (2026). https://mathoverflow.net/questions/511338
3. P. Frankl (1979); survey: Bruhn–Schaudt, Graphs Combin. 31 (2015) 2043–2074, arXiv:1309.3297.
4. J. Gilmer, arXiv:2211.09055 (2022).
5. Z3 theorem prover — https://github.com/Z3Prover/z3 ; Lean 4 — https://lean-lang.org .
