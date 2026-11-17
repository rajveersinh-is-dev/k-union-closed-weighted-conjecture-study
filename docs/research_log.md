# Research Log

## Phase 1 — Environment and source access (2026-11-17)

Working directory: `C:\Users\davea\Downloads\ee` (initially empty, not a git repo; `git init -b main` performed).

Available: git, `gh` (authenticated as `daveaddams91-dev`, scopes `repo`, `workflow`, etc.),
Python 3.14.6 with `sympy, numpy, networkx, scipy, matplotlib, z3, pysat, ortools`,
Lean 4.36.0 via elan, node.

NOT available: LaTeX / pdflatex / xelatex, Sage, R, Julia, pandoc. Consequence: the
manuscript is produced as Markdown (portable, human-checkable); no compiled PDF is
claimable. Lean formalization is available and used where practical.

## Phase 2 — Candidate discovery

Scanned: computationally attackable open conjectures (3-decomposition, Frankl UCC,
graceful tree, Caccetta–Häggkvist, list edge colouring, R(5,5)=43). Many spectral/Graffiti
conjectures are already refuted (Wagner 2021; Roucairol–Cazenave 2022–2025) and were rejected
on novelty/status grounds.

**Selected target (Phase 3):** the *k-union-closed weighted inequality conjecture* of
Veronica Phan (MathOverflow 511338, asked 2026-05-16), a generalization of her weighted
union-closed conjecture (MathOverflow 481791, asked 2024-11-04), which itself implies
Frankl's union-closed sets conjecture.

Reason for selection: (i) precisely stated with explicit quantifiers; (ii) verified open
(tagged `open-problems`, expert comments, no claimed resolution found); (iii) freshly posed
so a contribution has a clean novelty position; (iv) admits a genuine attack both
computationally (finite instances) and theoretically (the threshold question).

## Sources consulted (dates accessed 2026-11-17)

- MO 511338 "Frankl-like conjecture for k-union-closed family of sets" (via StackPrinter).
- MO 481791 "Strengthening of Frankl's union-closed sets conjecture: An algebraic approach".
- MathWorld "Union-Closed Sets Conjecture" (for context on the weight constant line).
- Wikipedia / Gil Kalai's blog (context: Gilmer 0.01 → (3-√5)/2 → Liu 0.38271; Costa–Sadhu 2026).

## Definitions adopted

`[n] = {1,...,n}`. For `p ≥ 2`, a family `F ⊆ 2^[n]` is **p-union-closed** if for every
`A ⊆ [n]` with `|A| ≥ p`, `U_A(F) := ⋃{S ∈ F : S ⊆ A} ∈ F`.
`p = 2` is ordinary union-closed. Ground-set hypothesis: `⋃F = [n]`.
Weight `w(S) = ∏_{j∈S} x_j` (empty product 1). Define
`D_i(F,x) = Σ_{S∈F, i∈S} w(S) − x_i Σ_{S∈F, i∉S} w(S)`.

**Conjecture C(n,p,t).** For every p-union-closed `F ⊆ 2^[n]` with `⋃F=[n]` and all reals
`x_i ≥ t = 2^(p−1) − 1`, there exists `i` with `D_i(F,x) ≥ 0`.

## Verified prior partial results

- `p = n`: proved (Phan, answer on MO 481791, 2026-05-15) for `x_i ≥ 2^(n−1)`; improved in a
  comment on MO 511338 to `x_i ≥ 2^(n−1) − 1`.
- `p ≥ 1 + ⌈log₂ n⌉`: proved by "Choice1979" (comment on MO 511338, 2026-05-27), via the
  lemma `x_i ≥ n−1` plus `[n]∈F`.
- For `p = 2` (Frankl weighted strengthening) the conjectured threshold `t=1` is open; an
  unconditional large-`x` threshold `x_i ≳ n/log n` was posted by Phan 2026-08-14 ("Claude Opus 5").

## Open gaps attacked here

Small `p` with `p < 1 + ⌈log₂ n⌉` (in particular `p = 3` and `n ≥ 5`) — no published proof
known to us. We investigate (a) counterexample search, (b) new sufficient thresholds,
(c) exhaustive verification of small `(n,p)`.

## Phases 4–15 — work performed and outcome

* State-of-the-art map reconstructed from MO 481791 and MO 511338 (full text via StackPrinter).
* Strategies generated: maximal-missing-set weighting, probabilistic reformulation, SMT search.
* Proved Lemmas 1–5 in `proofs/lemmas.md`. Two initially overstated/incorrect statements were
  corrected during review: Lemma 3(c) originally had a spurious `p≥3` restriction and a false
  remark about `p=2`; the honest version holds for all `p≥2`.
* Failed approaches preserved in `proofs/main_proof.md`:
  (i) $|R_k|\le2^{p-1}-1$ is false (family $2^{[n-1]}\cup\{[n]\}$);
  (ii) global $\alpha_i=1/x_i$ certificate fails for the same family at $p=3,n=5$;
  (iii) free-real Z3 SMT timed out.
* Computation: exhaustive $n=4$; Z3 UNSAT for $(5,3)$ at $x=1,2,3$ and $(6,3)$ at $x=1$;
  randomized hunt negative. These are supporting evidence only.
* Status re-verified by web search on 2026-11-17: MO 511338 still has no general solution.
* Honest verdict: promising but incomplete; conjecture remains open. Repository created
  privately and pushed; final hash recorded in `docs/final_report.md` and the final response.
* Lean: Lemma 1 was formalized in `formalization/Conjecture.lean`. Full `import Mathlib` was
  too slow, so targeted imports were used. The first two drafts failed to compile for concrete
  reasons (notation `in` vs `∈`; `Finset.sum_bij` argument order; a non-surjective codomain);
  these were repaired and the final file compiles cleanly (`lake env lean Conjecture.lean`).
  Lemma 1 is therefore machine-checked. No claim is made that the conjecture itself is verified.
