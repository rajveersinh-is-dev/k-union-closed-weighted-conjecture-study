import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

open scoped BigOperators
open Finset

/-!
  Algebraic lemma for the k-union-closed weighted inequality conjecture.

  For a finite ground type ι, a family F of subsets (encoded as `Finset (Finset ι)`),
  weights x : ι → ℝ, and an element i, set w(S) = ∏_{j∈S} x j.

  Lemma weighted_identity:
    Σ_{S∈F, i∈S} w(S) − x_i · Σ_{S∈F, i∉S} w(S)
      = x_i · Σ_{T ⊆ ι\{i}} w(T) · (1[T∪{i}∈F] − 1[T∈F]).

  In particular the SIGN of the left side equals the sign of the right-hand sum,
  so it does not depend on x_i.
-/

lemma weighted_identity {ι : Type*} [Fintype ι] [DecidableEq ι]
    (F : Finset (Finset ι)) (x : ι → ℝ) (i : ι) :
    (∑ S in F.filter (fun S => i ∈ S), ∏ j in S, x j)
        - x i * (∑ S in F.filter (fun S => i ∉ S), ∏ j in S, x j)
      = x i * (∑ T in (univ.erase i).powerset,
          (∏ j in T, x j) *
            ((if insert i T ∈ F then (1 : ℝ) else 0) - (if T ∈ F then 1 else 0))) := by
  classical
  let eraseSet (S : Finset ι) : Finset ι := S.erase i
  let U : Finset (Finset ι) := univ.erase i |>.powerset
  -- first sum reindex by erase
  have h1 : (∑ S in F.filter (fun S => i ∈ S), ∏ j in S, x j)
      = ∑ T in U, (if insert i T ∈ F then (∏ j in T, x j) * x i else 0) := by
    rw [← Finset.sum_filter]
    -- use sum_bij with S ↦ S.erase i
    refine Finset.sum_bij (fun S _ => S.erase i) ?_ ?_ ?_ ?_
    · intro S hS
      simp only [mem_filter, mem_univ, true_and] at hS
      simp [U, hS.1, erase_subset_iff]
    · intro S hS
      simp only [mem_filter, mem_univ, true_and] at hS
      have hiT : i ∉ S.erase i := by simp
      have hins : insert i (S.erase i) = S := by
        ext j; by_cases hji : j = i
        · subst hji; simp [hS.1]
        · simp [hji]
      rw [if_pos hS.2, hins]
      rw [prod_erase_mul _ _ hS.1]
      ring
    · intro a b ha hb h
      have hia : i ∈ a := (mem_filter.mp ha).2
      have hib : i ∈ b := (mem_filter.mp hb).2
      have ha' : insert i (a.erase i) = a := by ext j; by_cases hji : j = i <;> simp [hji, hia]
      have hb' : insert i (b.erase i) = b := by ext j; by_cases hji : j = i <;> simp [hji, hib]
      rw [← ha', ← hb', h]
    · intro T hT
      have hiT : i ∉ T := by
        have := (mem_powerset.mp hT)
        exact by simpa [U] using (show i ∉ T from by
          have hsub : T ⊆ univ.erase i := by simpa [U] using (mem_powerset.mp hT)
          exact fun hi => (mem_erase.mp (hsub hi)).1 hi)
      refine ⟨insert i T, ?_, ?_⟩
      · simp [hiT, hT]
      · simp [hiT]
  have h2 : (∑ S in F.filter (fun S => i ∉ S), ∏ j in S, x j)
      = ∑ T in U, (if T ∈ F then (∏ j in T, x j) else 0) := by
    rw [← Finset.sum_filter]
    refine Finset.sum_bij (fun S _ => S) ?_ ?_ ?_ ?_
    · intro S hS
      simp only [mem_filter, mem_univ, true_and] at hS
      have hsub : S ⊆ univ.erase i := by
        intro j hj; simp [hS.2, hj]
      exact by simpa [U] using (mem_powerset.mpr hsub)
    · intro S hS
      simp only [mem_filter, mem_univ, true_and] at hS
      rw [if_pos hS.1]
    · intro a b ha hb h; exact h
    · intro T hT
      refine ⟨T, ?_, rfl⟩
      have hsub : T ⊆ univ.erase i := by simpa [U] using (mem_powerset.mp hT)
      have hiT : i ∉ T := fun hi => (mem_erase.mp (hsub hi)).1 hi
      simp [hiT, hT]
  rw [h1, h2]
  simp_rw [mul_sub, ite_mul, mul_ite]
  rw [← Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro T hT
  ring
