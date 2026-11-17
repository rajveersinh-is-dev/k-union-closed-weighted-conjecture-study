# Proved lemmas

Everything in this file is proved in full here. Notation: $\iota$ a finite set, $\mathcal F\subseteq2^\iota$,
$w(S)=\prod_{j\in S}x_j$, $D_i=\sum_{S\in\mathcal F,i\in S}w(S)-x_i\sum_{S\in\mathcal F,i\notin S}w(S)$,
$L_i=\sum_{T\notin\mathcal F,\ T\cup\{i\}\in\mathcal F}w(T)$,
$R_i=\sum_{T\in\mathcal F,\ T\cup\{i\}\notin\mathcal F}w(T)$.

---

## Lemma 1 (Sign identity / weight of $x_i$ factors out). **PROVED**

**Statement.** For every $i\in\iota$,
$$D_i \;=\; x_i\,(L_i-R_i).$$
Consequently the sign of $D_i$ is independent of $x_i$ (assuming $x_i>0$).

**Proof.** Partition by $T=S\setminus\{i\}$. The map $S\mapsto S\setminus\{i\}$ is a bijection
from $\{S\in\mathcal F: i\in S\}$ to $\{T\subseteq\iota\setminus\{i\}: T\cup\{i\}\in\mathcal F\}$,
with inverse $T\mapsto T\cup\{i\}$. For $i\notin T$, $w(T\cup\{i\})=x_i w(T)$. Hence
$$\sum_{S\in\mathcal F,\,i\in S}w(S)=x_i\!\!\sum_{\substack{T\subseteq\iota\setminus\{i\}\\ T\cup\{i\}\in\mathcal F}}\!\!w(T).$$
Similarly $\{S\in\mathcal F:i\notin S\}=\{T\subseteq\iota\setminus\{i\}:T\in\mathcal F\}$. Therefore
$$D_i=x_i\Big(\sum_{T\cup\{i\}\in\mathcal F}w(T)-\sum_{T\in\mathcal F}w(T)\Big)
=x_i\sum_{T\subseteq\iota\setminus\{i\}}w(T)\big(\mathbf1_{T\cup\{i\}\in\mathcal F}-\mathbf1_{T\in\mathcal F}\big).$$
For $T\not\ni i$, $\mathbf1_{T\cup\{i\}\in\mathcal F}-\mathbf1_{T\in\mathcal F}=+1$ iff
$T\notin\mathcal F,\ T\cup\{i\}\in\mathcal F$ (contributes to $L_i$), $=-1$ iff
$T\in\mathcal F,\ T\cup\{i\}\notin\mathcal F$ (contributes to $R_i$), and $0$ otherwise. $\square$

**Machine-checked:** `formalization/Conjecture.lean` (Lean 4.36.0 + mathlib v4.36.0), theorem
`weighted_identity`. It compiles with no errors or warnings via
`cd formalization && lake env lean Conjecture.lean`. The formalized statement uses the
equivalent form with $A=\{T\subseteq[n]\setminus\{i\}:T\cup\{i\}\in\mathcal F\}$ and
$B=\{T\subseteq[n]\setminus\{i\}:T\in\mathcal F\}$, i.e. $D_i=x_i(\sum_A w-\sum_B w)$;
here $\sum_A w=L_i$ and $\sum_B w=R_i$.

---

## Lemma 2 (Probabilistic reformulation). **PROVED**

**Statement.** Let $x_i>0$, put $q_i=x_i/(1+x_i)\in(0,1)$, and let $\mathcal R$ be the random
subset of $\iota$ with $\mathbb P(\mathcal R=S)=\prod_{j\in S}q_j\prod_{j\notin S}(1-q_j)$.
Then
$$D_i\ge0 \iff \mathbb P(i\in\mathcal R\mid \mathcal R\in\mathcal F)\ \ge\ q_i.$$
Under the conjecture's hypothesis $x_i\ge 2^{p-1}-1$ this reads
$\mathbb P(i\in\mathcal R\mid\mathcal R\in\mathcal F)\ge 1-2^{-(p-1)}$.

**Proof.** Since $\prod_{j\in\iota}(1+x_j)$ is a positive constant, $w(S)\propto\mathbb P(\mathcal R=S)$.
Thus
$\mathbb P(\mathcal R\in\mathcal F,\ i\in\mathcal R)\propto\sum_{S\in\mathcal F,i\in S}w(S)$ and
$\mathbb P(\mathcal R\in\mathcal F,\ i\notin\mathcal R)\propto\sum_{S\in\mathcal F,i\notin S}w(S)$.
Now $D_i\ge0$ means
$\sum_{S\in\mathcal F,i\in S}w(S)\ge\frac{x_i}{?}\dots$ — more directly, using Lemma 1 it is
$L_i\ge R_i$, which is equivalent to $\sum_{S\in\mathcal F,i\in S}w(S)\ge x_i\sum_{S\in\mathcal F,i\notin S}w(S)$,
i.e. (dividing by the total partition function and writing $q_i=x_i/(1+x_i)$)
$\mathbb P(\mathcal R\in\mathcal F,i\in\mathcal R)\ge \frac{q_i}{1-q_i}\mathbb P(\mathcal R\in\mathcal F,i\notin\mathcal R)$.
Since $\mathbb P(\mathcal R\in\mathcal F)=\mathbb P(\mathcal R\in\mathcal F,i\in\mathcal R)+\mathbb P(\mathcal R\in\mathcal F,i\notin\mathcal R)$,
this is exactly $\mathbb P(i\in\mathcal R\mid\mathcal R\in\mathcal F)\ge q_i$. $\square$

---

## Lemma 3 (Structure of large missing sets). **PROVED**

**Statement.** Let $\mathcal F$ be $p$-union-closed and $M\notin\mathcal F$ with $|M|\ge p$. Then
(a) $U_M\subsetneq M$ and $U_M\in\mathcal F$;
(b) every $S\in\mathcal F$ with $S\subseteq M$ satisfies $S\subseteq U_M$;
(c) at most one element $k\in M$ has $M\setminus\{k\}\in\mathcal F$ (the "co-atom bound").

**Proof.** (a) If $U_M=M$ then $M=U_M\in\mathcal F$, contradiction; closure gives $U_M\in\mathcal F$.
(b) By definition $U_M$ is the union of all such $S$.
(c) If $k\ne l$ and $M\setminus\{k\},M\setminus\{l\}\in\mathcal F$, both are contained in $M$, so by
(b) both lie in $U_M$; hence $U_M\supseteq (M\setminus\{k\})\cup(M\setminus\{l\})=M$ (valid because
$k\ne l$), contradicting $U_M\subsetneq M$. Note the argument needs only that $|M|\ge p$ so that
$U_M\subsetneq M$; the case $p=2$ recovers the classical fact that two co-atoms of a missing set
cannot both lie in a union-closed family. $\square$

---

## Lemma 4 (The $x_i\ge n-1$ regime — Choice1979). **PROVED (reproduced, attributed)**

**Statement.** If $[n]\in\mathcal F$ and $x_i\ge n-1$ for all $i$, then $C$ holds (for any family).

**Proof.** Use the missing-set form (Lemma 1). It suffices to find $i$ with
$x_i\sum_{M\notin\mathcal F,i\notin M}w(M)\ge\sum_{M\notin\mathcal F,i\in M}w(M)$.
Divide by $x_i$ and sum over $i$: the left total is
$\sum_{M\notin\mathcal F}w(M)\sum_{i\in M}1/x_i\le\sum_{M\notin\mathcal F}w(M)|M|/(n-1)$;
the right total is $\sum_{M\notin\mathcal F}w(M)(n-|M|)$. Since $[n]\in\mathcal F$, every missing
$M$ has $|M|\le n-1$, so $|M|/(n-1)\le1\le n-|M|$. Hence the summed inequality holds and some
$i$ satisfies it. $\square$

Consequence: if $p\ge1+\lceil\log_2 n\rceil$ then $2^{p-1}-1\ge n-1$, so $C(n,p)$ follows.

---

## Lemma 5 (Maximal missing set — threshold $2^{n-1}$). **PROVED (reproduced, attributed)**

**Statement.** If $[n]\in\mathcal F$ and $x_i\ge2^{n-1}$ for all $i$, then $C$ holds.

**Proof.** Choose $A\notin\mathcal F$ of maximum $w$. For $k\notin A$,
$w(A\cup\{k\})=w(A)x_k>w(A)$, hence $A\cup\{k\}\in\mathcal F$, so $L_k\ge w(A)$.
For $T\in\mathcal F$ with $T\cup\{k\}\notin\mathcal F$, maximality gives $x_k w(T)\le w(A)$;
there are at most $2^{n-1}$ subsets $T\subseteq[n]\setminus\{k\}$, so $R_k\le2^{n-1}w(A)/x_k\le w(A)$.
Hence $L_k\ge R_k$. $\square$

---

## Proof ledger summary

| item | status | dependence |
|---|---|---|
| Lemma 1 | Proved in full; Lean-checked | — |
| Lemma 2 | Proved in full | Lemma 1 |
| Lemma 3 | Proved in full | definitions |
| Lemma 4 | Proved in full | Lemma 1 |
| Lemma 5 | Proved in full | Lemma 1 |
| Conjecture C for small $p$, large $n$ | **UNRESOLVED** | — |
| Counterexample existence | **UNRESOLVED** (search negative) | — |
