# Problem dossier

## 1. Exact statement

Let $n\ge 2$ and $2\le p\le n$. Write $[n]=\{1,\dots,n\}$.

**Definition.** $\mathcal F\subseteq 2^{[n]}$ is *$p$-union-closed* if for every $A\subseteq[n]$
with $|A|\ge p$,
$$U_A(\mathcal F):=\bigcup\{S\in\mathcal F: S\subseteq A\}\in\mathcal F.$$
For $p=2$ this is exactly "closed under binary union" (a union-closed family).

**Conjecture (C).** Let $\mathcal F\subseteq2^{[n]}$ be $p$-union-closed with $\bigcup_{S\in\mathcal F}S=[n]$,
and let $x_1,\dots,x_n$ be reals with $x_i\ge 2^{p-1}-1$ for every $i$. Then there exists
$i\in[n]$ such that
$$\sum_{\substack{S\in\mathcal F\\ i\in S}}\ \prod_{j\in S}x_j
\;\ge\;
x_i\sum_{\substack{S\in\mathcal F\\ i\notin S}}\ \prod_{j\in S}x_j.$$

The displayed inequality is equivalent (divide by $x_i>0$, expand $S\ni i$ as $T\cup\{i\}$)
to the *boundary form*
$$L_i(\mathcal F,x)-R_i(\mathcal F,x)\ge0,\qquad
L_i=\!\!\sum_{\substack{T\notin\mathcal F\\ T\cup\{i\}\in\mathcal F}}\!\!w(T),\quad
R_i=\!\!\sum_{\substack{T\in\mathcal F\\ T\cup\{i\}\notin\mathcal F}}\!\!w(T),\quad w(T)=\prod_{j\in T}x_j.$$

## 2. Provenance and status

* $p=2$ case: Veronica Phan, MathOverflow **481791**, asked 2024-11-04, tagged `open-problems`.
  With all $x_i=1$ it is exactly Frankl's union-closed sets conjecture (Frankl 1979).
* General $p$: Veronica Phan, MathOverflow **511338**, asked 2026-05-16, tagged
  `open-problems`, `co.combinatorics`, `algebraic-combinatorics`.
* Verified status on 2026-11-17: no resolution found. The question remains open; expert
  comments prove only the large-$p$ regime $p\ge 1+\lceil\log_2 n\rceil$ and (for $p=2$) a
  large-$x$ regime. See `literature_review.md`.

## 3. Why it matters

* For $p=2$, $x_i\equiv1$ recovers Frankl's conjecture — one of the central open problems in
  extremal set theory; the weighted version is a strictly stronger algebraic strengthening.
* The parameter $p$ interpolates between "union-closed" ($p=2$) and "no closure constraint at
  all" ($p=n$, where the optimal threshold $2^{n-1}-1$ is known). It creates a *threshold
  function* $N(\mathcal U)$ for closure properties $\mathcal U$, as highlighted in the
  original question.
* The conjecture is young (2026), so a contribution has a clean novelty position.

## 4. Known partial results (verified)

| result | hypothesis | threshold | source |
|---|---|---|---|
| $p=n$ | any family, $[n]\in\mathcal F$ | $x_i\ge 2^{n-1}$ | Phan, answer on MO 481791 (2026-05-15) |
| $p=n$ sharpened | any family | $x_i\ge 2^{n-1}-1$ | Choice1979, comment on MO 511338 |
| $p\ge 1+\lceil\log_2 n\rceil$ | $p$-union-closed | $x_i\ge 2^{p-1}-1$ (since $2^{p-1}-1\ge n-1$) | Choice1979, comment on MO 511338 |
| $p=2$, large $x$ | union-closed | $1/(1+x_k)\le\prod_i x_i/(1+x_i)$; in particular $x_i\gtrsim n/\log n$ | Phan, comment on MO 481791 (2026-08-14) |

## 5. The precise gap

For $p < 1+\lceil\log_2 n\rceil$ (equivalently $n>2^{p-1}$), in particular for $p=3$ and
$n\ge5$, no proof of $C(n,p)$ was found in the literature. This is the gap attacked here.

**Why small $p$ is genuinely hard.** If $\mathcal F$ is 2-union-closed then it is also
$p$-union-closed for every $p\ge2$ (larger $p$ imposes fewer constraints). Hence $C(n,p)$ with
threshold $x_i\ge1$ for any fixed $p\ge2$ would imply Frankl's conjecture. The conjecture's
threshold $2^{p-1}-1>1$ is therefore a deliberate weakening that makes small-$p$ cases
plausible; lowering it to $1$ is at least as hard as Frankl.

## 6. Three attack strategies

1. **Counterexample search.** Encode $p$-union-closedness and the failure of all $D_i\ge0$
   as SAT / SMT constraints. A satisfying model would refute the conjecture.
   *Feasibility:* finite, exact; but the nonlinear real constraints are hard for current SMT.
2. **Maximal-missing-set weighting.** Choose $A\notin\mathcal F$ of maximum weight; for
   $k\notin A$ one has $A\cup\{k\}\in\mathcal F$, hence $L_k\ge w(A)$; bound $R_k$.
   *Feasibility:* proves the $p=n$ case and the $x_i\ge n-1$ case; stalls for small $p$.
3. **Probabilistic reformulation.** With $p_j=x_j/(1+x_j)$ and $R$ the product-random subset,
   $D_i\ge0 \iff \mathbb P(i\in R\mid R\in\mathcal F)\ge p_i$.
   *Feasibility:* gives clean lemmas and a compact view; no general proof obtained.

## 7. What a resolution would add

A proof of $C(n,2)$ would prove the weighted algebraic strengthening of Frankl's conjecture
(and Frankl itself). A proof for all $p$ with threshold $2^{p-1}-1$ would establish the full
threshold function for the hierarchy of $p$-union-closure properties.

## 8. Decision

Selected: significance high, statement clarity very high, novelty high (young conjecture),
attackability moderate. Scored (weights from the master prompt): significance 9, novelty
8, tractability 5, conceptual advance 7, clarity 10, community 6 → weighted total
≈ **7.5/10**. Chosen over Frankl itself (tractability), Ramsey $R(5,5)$ (too hard),
graceful trees / Caccetta–Häggkvist / LECC (believed true, no small certificate expected).
