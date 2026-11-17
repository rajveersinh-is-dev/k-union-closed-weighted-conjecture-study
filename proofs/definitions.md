# Definitions and conventions

* $[n]=\{1,\dots,n\}$; $2^{[n]}$ is its power set.
* For $p\ge2$, $\mathcal F\subseteq2^{[n]}$ is **$p$-union-closed** if for all $A\subseteq[n]$ with
  $|A|\ge p$, $U_A(\mathcal F)=\bigcup\{S\in\mathcal F:S\subseteq A\}\in\mathcal F$.
  For $p=2$ this is ordinary union-closedness.
* Ground-set hypothesis: $\bigcup_{S\in\mathcal F}S=[n]$. (When $p\le n$ this forces
  $[n]=U_{[n]}\in\mathcal F$.)
* $w(S)=\prod_{j\in S}x_j$ (empty product $=1$), $x_j>0$.
* $D_i=\sum_{S\in\mathcal F,\,i\in S}w(S)-x_i\sum_{S\in\mathcal F,\,i\notin S}w(S)$.
* $L_i=\sum_{T\notin\mathcal F,\,T\cup\{i\}\in\mathcal F}w(T)$,
  $R_i=\sum_{T\in\mathcal F,\,T\cup\{i\}\notin\mathcal F}w(T)$ (boundary form).
* Missing sets $\mathcal M=2^{[n]}\setminus\mathcal F$; maximal missing sets
  $\mathcal R=\{R\in\mathcal M:\ k\notin R\Rightarrow R\cup\{k\}\in\mathcal F\}$.
* A **co-atom** of $M$ is $M\setminus\{k\}$ for $k\in M$.
* $q_i=x_i/(1+x_i)$; $\mathcal R_q$ is the product-random subset with
  $\mathbb P(\mathcal R_q=S)=\prod_{j\in S}q_j\prod_{j\notin S}(1-q_j)$.
* Conjecture $C(n,p)$: for all $p$-union-closed $\mathcal F$ with $\bigcup\mathcal F=[n]$ and all
  $x_i\ge2^{p-1}-1$, some $i$ has $D_i\ge0$.
