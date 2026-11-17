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
