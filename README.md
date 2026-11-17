# Research project: a weighted inequality for $k$-union-closed set families

## Status (honest summary)

**This project does NOT resolve the target conjecture.** The target is a genuinely open
conjecture of Veronica Phan (MathOverflow, 2026) generalizing Frankl's union-closed sets
conjecture. What is established here is:

* a precise problem dossier and verified status report;
* three **proved** structural lemmas about the weighted inequality (sign identity,
  probabilistic reformulation, co-atom bound); the sign identity is machine-verified in
  Lean 4 (`formalization/Conjecture.lean`, compiles cleanly with mathlib v4.36.0);
* a self-contained reproduction, with full proofs and attribution, of the currently known
  general sufficient conditions;
* **computational evidence** (exhaustive for $n\le 4$; Z3 UNSAT certificates for selected
  $(n,p,x)$ instances; randomized search) that the conjecture holds in small cases, and the
  observation that the conjectured threshold $2^{p-1}-1$ is not attained for small $n$.

The principal deliverable is therefore a rigorous partial investigation, **not** a proof,
disproof, or S-tier resolution. See [`results/theorem_status.md`](results/theorem_status.md).

## Repository layout

```
docs/        problem dossier, literature review, novelty audit, proof ledger,
             adversarial reviews, research log
paper/       main.md  — self-contained manuscript (Markdown; no LaTeX toolchain available)
proofs/      definitions, lemmas, main_proof (partial results only)
formalization/  Lean 4 + mathlib formalization of the sign identity
experiments/ reproducible Python/Z3 scripts
results/     theorem status and verification report
```

## Key definitions

`[n]={1,…,n}`. A family `F ⊆ 2^[n]` is **p-union-closed** if for all `A⊆[n]` with `|A|≥p`,
`⋃{S∈F : S⊆A} ∈ F`. (For `p=2` this is ordinary union-closed.)
With `w(S)=∏_{j∈S}x_j`, define
`D_i(F,x) = Σ_{S∈F, i∈S} w(S) − x_i Σ_{S∈F, i∉S} w(S)`.

**Conjecture C(n,p).** If `F` is p-union-closed, `⋃F=[n]`, and `x_i ≥ 2^(p-1)−1` for all `i`,
then some `i` has `D_i(F,x) ≥ 0`.

## Reproduce

```
python experiments/src/enumerate_small.py 4
python experiments/src/smt_search.py 5 3 fixed 180000
python experiments/src/random_search.py 5 3 3000
cd formalization && lake env lean Conjecture.lean
```
