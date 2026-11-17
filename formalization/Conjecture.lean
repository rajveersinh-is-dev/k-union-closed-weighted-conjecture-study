import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

open scoped BigOperators
open Finset

/-!
  Algebraic identity underlying the k-union-closed weighted inequality conjecture.

  For a finite ground type ι, a family F ⊆ 2^ι (as `Finset (Finset ι)`), weights x : ι → ℝ,
  and i ∈ ι, let w(S) = ∏_{j∈S} x j and
      D_i = Σ_{S∈F, i∈S} w(S) − x_i Σ_{S∈F, i∉S} w(S).
  With U = powerset(ι \ {i}), set
      A = {T ∈ U : T ∪ {i} ∈ F},   B = {T ∈ U : T ∈ F}.
  Then D_i = x_i (Σ_{T∈A} w(T) − Σ_{T∈B} w(T)).
  In particular the sign of D_i does not depend on x_i (for x_i > 0).

  A = {T : T ∉ F, T∪{i} ∈ F} and B = {T : T ∈ F, T∪{i} ∉ F}, so the bracket is L_i − R_i.
-/

lemma weighted_identity {ι : Type*} [Fintype ι] [DecidableEq ι]
    (F : Finset (Finset ι)) (x : ι → ℝ) (i : ι) :
    let U : Finset (Finset ι) := (univ.erase i).powerset
    let A : Finset (Finset ι) := U.filter (fun T => insert i T ∈ F)
    let B : Finset (Finset ι) := U.filter (fun T => T ∈ F)
    (∑ S ∈ F.filter (fun S => i ∈ S), ∏ j ∈ S, x j)
        - x i * (∑ S ∈ F.filter (fun S => i ∉ S), ∏ j ∈ S, x j)
      = x i * ((∑ T ∈ A, ∏ j ∈ T, x j) - (∑ T ∈ B, ∏ j ∈ T, x j)) := by
  classical
  dsimp only
  let U : Finset (Finset ι) := (univ.erase i).powerset
  let A : Finset (Finset ι) := U.filter (fun T => insert i T ∈ F)
  let B : Finset (Finset ι) := U.filter (fun T => T ∈ F)

  have h_not_mem_of_mem_U : ∀ {T : Finset ι}, T ∈ U → i ∉ T := by
    intro T hTU
    have hsub : T ⊆ univ.erase i := by simpa [U] using (Finset.mem_powerset.mp hTU)
    intro hi
    exact (Finset.mem_erase.mp (hsub hi)).1 rfl

  have h1 : (∑ S ∈ F.filter (fun S => i ∈ S), ∏ j ∈ S, x j)
      = x i * (∑ T ∈ A, ∏ j ∈ T, x j) := by
    rw [Finset.mul_sum]
    refine Finset.sum_bij (fun S _ => S.erase i) ?mem ?inj ?surj ?val
    · intro S hS
      have hSF : S ∈ F := (Finset.mem_filter.mp hS).1
      have hiS : i ∈ S := (Finset.mem_filter.mp hS).2
      have hsub : S.erase i ⊆ univ.erase i := by
        intro j hj
        simp only [Finset.mem_erase] at hj
        exact Finset.mem_erase.mpr ⟨hj.1, Finset.mem_univ j⟩
      have hTU : S.erase i ∈ U := by simpa [U] using (Finset.mem_powerset.mpr hsub)
      have hins : insert i (S.erase i) = S := by
        ext j; by_cases hji : j = i <;> simp [hji, hiS]
      exact Finset.mem_filter.mpr ⟨hTU, by simpa [hins] using hSF⟩
    · intro S hS T hT hEq
      have hiS : i ∈ S := (Finset.mem_filter.mp hS).2
      have hiT : i ∈ T := (Finset.mem_filter.mp hT).2
      have hinsS : insert i (S.erase i) = S := by
        ext j; by_cases hji : j = i <;> simp [hji, hiS]
      have hinsT : insert i (T.erase i) = T := by
        ext j; by_cases hji : j = i <;> simp [hji, hiT]
      rw [← hinsS, ← hinsT, hEq]
    · intro T hT
      have hTU : T ∈ U := (Finset.mem_filter.mp hT).1
      have hTF : insert i T ∈ F := (Finset.mem_filter.mp hT).2
      have hiT : i ∉ T := h_not_mem_of_mem_U hTU
      refine ⟨insert i T, ?_, ?_⟩
      · exact Finset.mem_filter.mpr ⟨hTF, by simp⟩
      · simp [hiT]
    · intro S hS
      have hiS : i ∈ S := (Finset.mem_filter.mp hS).2
      rw [mul_comm]
      exact (Finset.prod_erase_mul (s := S) (a := i) (f := fun j => x j) hiS).symm

  have hF2 : F.filter (fun S => i ∉ S) = B := by
    ext S
    constructor
    · intro h
      have hSF : S ∈ F := (Finset.mem_filter.mp h).1
      have hiS : i ∉ S := (Finset.mem_filter.mp h).2
      have hsub : S ⊆ univ.erase i := by
        intro j hj
        exact Finset.mem_erase.mpr ⟨by intro hji; subst hji; exact hiS hj, Finset.mem_univ j⟩
      exact Finset.mem_filter.mpr ⟨by simpa [U] using (Finset.mem_powerset.mpr hsub), hSF⟩
    · intro h
      have hSU : S ∈ U := (Finset.mem_filter.mp h).1
      have hSF : S ∈ F := (Finset.mem_filter.mp h).2
      exact Finset.mem_filter.mpr ⟨hSF, h_not_mem_of_mem_U hSU⟩

  have h2 : (∑ S ∈ F.filter (fun S => i ∉ S), ∏ j ∈ S, x j)
      = ∑ T ∈ B, ∏ j ∈ T, x j := by
    rw [hF2]

  rw [h1, h2]
  ring
