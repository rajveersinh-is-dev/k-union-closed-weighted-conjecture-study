# Final report

## 1. Executive verdict

**Promising but incomplete result.** The target conjecture (Phan, 2026) was correctly
identified, its status verified as open, a dossier produced, three structural lemmas proved
(the sign identity machine-checked in Lean 4), the known sufficient regimes reproduced with
full proofs, and
computational evidence gathered. The conjecture itself is **neither proved nor disproved**.

## 2. Problem identification

See `problem_statement.md`. Target: the $k$-union-closed weighted inequality conjecture of
Veronica Phan (MathOverflow 511338, 2026-05-16), generalizing her 2024 weighted strengthening of
Frankl's union-closed sets conjecture (MathOverflow 481791). Status before research: open,
verified via tags, expert comments and literature search; partial results known only for
$p\ge1+\lceil\log_2 n\rceil$ and a large-$x$ regime for $p=2$.

## 3. Main mathematical contribution

Proved (see `proofs/lemmas.md`):
* $D_i=x_i(L_i-R_i)$ — sign independent of $x_i$ (Lean-checked, subject to build);
* probabilistic reformulation via a product-random subset;
* missing-set structure and co-atom bound for $p$-union-closed families;
* full self-contained proofs (attributed) of the regimes $x_i\ge n-1$ and $x_i\ge2^{n-1}$.

No claim of resolving the conjecture is made.

## 4. Proof audit

Each lemma is proved line-by-line; exceptional case $x_i>0$ noted; the $p=2$ special case of
Lemma 3 was corrected during review (recorded in `adversarial_reviews.md`). Lemma 1 was
independently machine-checked in Lean 4 (`lake env lean Conjecture.lean`, clean compile);
the Lean proof uses a different route (filtered-powerset reindexing) than the paper proof.
Remaining uncertainty: the general conjecture.

## 5. Novelty and significance

Young conjecture, clean novelty position for the *question*, but our lemmas are elementary and
not presented as a research-level novelty; see `novelty_audit.md`. Closest prior results are
Phan (2024, 2026) and Choice1979 (2026), all attributed.

## 6. Adversarial review

Three personas (same model — not independent) raised: overclaiming, MathOverflow status
reliability, a flawed lemma statement, and insufficient novelty. All but status-certainty and
Lean build were resolved; see `adversarial_reviews.md`.

## 7. Computational and formal verification

Exact commands and outcomes in `results/verification_report.md`. Exhaustive $n=4$, Z3 UNSAT for
five fixed-parameter instances, heuristic random search, and a clean Lean 4 compile of Lemma 1.
Free-real SMT timed out. CI checks finite scripts only.

## 8. Honest assessment

Correctness/completeness of what is claimed: 9/10 (all claimed lemmas proved; conjecture not
claimed). Novelty: 3/10. Importance of resolved problem: 0/10 (nothing resolved). Conceptual
depth: 5/10. Reproducibility: 8/10. Weighted ≈ **5.0/10** — NOT S-tier; consistent with
"promising but incomplete".

## 9. GitHub delivery

Repository: `https://github.com/rajveersinh-is-dev/k-union-closed-weighted-conjecture-study`
(PRIVATE), branch `main`. These delivery details were recorded at commit
`be4bb356a8557136b3e983a84f15d1af64c6293c`; the current HEAD is the latest commit on `main`.
After every push, `git ls-remote origin refs/heads/main` was verified equal to local HEAD.
Key paths:
`paper/main.md`, `proofs/lemmas.md`, `formalization/Conjecture.lean`,
`experiments/src/*`, `results/theorem_status.md`, `results/verification_report.md`.

## 10. Remaining work

Prove or refute $C(n,3)$ for $n\ge5$ at $x_i\ge3$; determine whether the optimal threshold is
much smaller (computations suggest possibly $1$ for small $n$, though threshold $1$ for any
fixed $p$ would imply Frankl); combine Theorem 3 with maximal-missing-set arguments; extend
the free-real SMT verification with better encodings.

## 11. Reproducibility

See README and `results/verification_report.md`.
