# Machine-readable-ish status of each central claim

| claim | category | status |
|---|---|---|
| Target conjecture C (Phan 2026) | conjecture | OPEN (not resolved here) |
| Lemma 1 sign identity | proved theorem | Proved in full; Lean file provided (build status in verification report) |
| Lemma 2 probabilistic form | proved theorem | Proved in full |
| Lemma 3 missing-set structure / co-atom bound | proved theorem | Proved in full |
| Lemma 4 $x_i\ge n-1$ regime | known result (attributed) | Proved here, self-contained |
| Lemma 5 $x_i\ge2^{n-1}$ regime | known result (attributed) | Proved here, self-contained |
| $C(n,p)$ for all $p$, $n\le4$ | computational evidence | Exhaustive enumeration at $x_i=t$; true |
| $C(5,3)$ at $x=1,2,3$ | computational evidence | Z3 UNSAT (no counterexample) |
| $C(6,3)$ at $x=1$ | computational evidence | Z3 UNSAT |
| Threshold $2^{p-1}-1$ sharp for small $n$ | refuted for small $n$ | For $(n,p)=(5,3)$ even $x=1$ suffices |
| General proof / disproof of C | — | NOT obtained |

Verdict per master-prompt taxonomy: **Promising but incomplete result** (rigorous lemmas and
verified computations, but the open conjecture remains open).
