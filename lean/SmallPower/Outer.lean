import Mathlib
import SmallPower.Statement
import SmallPower.Count
import SmallPower.Tree

/-!
# The outside of the proof

`Theorem3` is the inside (sections 3 to 7 of the page): an arrangement in, a numbering out.  Here it is **stated**
(`def`), and the theorem for every tree is derived from it and stage 1.  The constants may depend on `D` in any way.
-/

open SimpleGraph Finset

namespace SmallPower

/-- **Theorem 3 of the page**, with constants `C`, `E` depending only on the number of layers. -/
def Theorem3 : Prop :=
  ∀ D : ℕ, ∃ C E : ℕ, ∀ (V ι : Type) [Fintype V] [DecidableEq V] [Fintype ι] [DecidableEq ι]
    (A : Arrangement V ι), A.Good → (∀ w, w ≠ A.top → A.ht w < D) → ∀ S : ℕ, (∀ w, w ≠ A.top → A.s w ≤ S) →
    2 ≤ Fintype.card V → ∃ f : V ≃ Fin (Fintype.card V), ∀ t ≤ Fintype.card V - 1,
      t ≤ (A.edges.filter fun d => Nearly.len f d ≤ t).card
          + (2 * A.s A.top + S * (C * Nat.clog 2 (Fintype.card V) ^ E)) ∧
      (A.edges.filter fun d => Nearly.len f d ≤ t).card
        ≤ t + (2 * A.s A.top + S * (C * Nat.clog 2 (Fintype.card V) ^ E))

/-- Every tree: the `k`-th shortest edge has length within `n^(1/D)` times a power of `log n` of `k`. -/
def SmallPowerLayers : Prop :=
  ∀ D : ℕ, 1 ≤ D → ∃ C E : ℕ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsTree → 2 ≤ Fintype.card V →
    ∃ f : V ≃ Fin (Fintype.card V),
      let l := (G.edgeSet.toFinite.toFinset.val.map (Nearly.len f)).sort (· ≤ ·)
      ∀ (i : ℕ) (hi : i < l.length),
        |(l[i] : ℝ) - (i + 1)| ≤
          (Fintype.card V : ℝ) ^ ((1 : ℝ) / D) * (C * (Nat.clog 2 (Fintype.card V) : ℝ) ^ E)

/-- Every tree: every length right up to an arbitrarily small power of `n`. -/
def SmallPowerEps : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsTree → 2 ≤ Fintype.card V →
    ∃ f : V ≃ Fin (Fintype.card V),
      let l := (G.edgeSet.toFinite.toFinset.val.map (Nearly.len f)).sort (· ≤ ·)
      ∀ (i : ℕ) (hi : i < l.length), |(l[i] : ℝ) - (i + 1)| ≤ K * (Fintype.card V : ℝ) ^ ε

theorem layers_of_theorem3 (h3 : Theorem3) : SmallPowerLayers := by
  classical
  intro D D1
  obtain ⟨C, E, h⟩ := h3 D
  refine ⟨5 * C + 15, E, fun V _ G hG n2 => ?_⟩
  set n := Fintype.card V with hn
  set x : ℝ := (n : ℝ) ^ ((1 : ℝ) / D) with hx
  have nR : (2 : ℝ) ≤ n := by exact_mod_cast n2
  have DR : (0 : ℝ) < D := by exact_mod_cast D1
  have x1 : 1 < x := Real.one_lt_rpow (by linarith) (by positivity)
  set k := ⌈x⌉₊ with hk
  have k2 : 2 ≤ k := Nat.lt_ceil.2 (by simpa using x1)
  have kx : (k : ℝ) ≤ x + 1 := (Nat.ceil_lt_add_one (by linarith)).le
  have nk : n ≤ k ^ D := by
    have h1 : x ^ D = n := by
      rw [hx, one_div]
      exact Real.rpow_inv_natCast_pow (Nat.cast_nonneg _) (by omega)
    have h2 : x ^ D ≤ (k : ℝ) ^ D := pow_le_pow_left₀ (by linarith) (Nat.le_ceil x) D
    rw [h1] at h2
    exact_mod_cast h2
  obtain ⟨ι, _, _, A, edges, -, good, low, size⟩ := exists_arrangement G hG D k k2 nk
  obtain ⟨f, hf⟩ := h V ι A good low (2 * k + 1) (fun w _ => size w) n2
  refine ⟨f, ?_⟩
  intro l i hi
  set lam := Nat.clog 2 n with hlam
  have lam1 : 1 ≤ lam := Nat.clog_pos (by omega) n2
  set Δ := 2 * A.s A.top + (2 * k + 1) * (C * lam ^ E) with hΔ
  set s := G.edgeSet.toFinite.toFinset.val.map (Nearly.len f) with hs
  have eset : G.edgeSet.toFinite.toFinset = A.edges := by
    rw [edges]; ext d; simp
  have countP : ∀ t, s.countP (· ≤ t) = (A.edges.filter fun d => Nearly.len f d ≤ t).card := by
    intro t
    rw [hs, eset, Multiset.countP_map]
    rfl
  have range : ∀ y ∈ s, 1 ≤ y ∧ y ≤ n - 1 := by
    intro y hy
    obtain ⟨d, hd, rfl⟩ := Multiset.mem_map.1 hy
    have hd' : d ∈ G.edgeSet := by simpa using hd
    induction d using Sym2.ind with
    | _ a b =>
      have ne : a ≠ b := G.ne_of_adj hd'
      have ne' : (f a : ℕ) ≠ (f b : ℕ) := fun e => ne (f.injective (Fin.ext e))
      have h1 := (f a).isLt
      have h2 := (f b).isLt
      rw [Nearly.len_mk, Nat.dist]
      omega
  have near := count_sorted s n Δ range (fun t ht => by rw [countP]; exact hf t ht) i hi
  have bound : (Δ : ℝ) ≤ x * ((5 * C + 15 : ℕ) * (lam : ℝ) ^ E) := by
    have size' : (2 * k + 1 : ℝ) ≤ 5 * x := by linarith
    have top : (A.s A.top : ℝ) ≤ 5 * x := by
      have := size A.top
      have : (A.s A.top : ℝ) ≤ 2 * k + 1 := by exact_mod_cast this
      linarith
    have p1 : (1 : ℝ) ≤ (lam : ℝ) ^ E := one_le_pow₀ (by exact_mod_cast lam1)
    have C0 : (0 : ℝ) ≤ C := Nat.cast_nonneg _
    have x0 : 0 ≤ x := by linarith
    have h1 : (2 * k + 1 : ℝ) * (C * (lam : ℝ) ^ E) ≤ 5 * x * (C * (lam : ℝ) ^ E) :=
      mul_le_mul_of_nonneg_right size' (mul_nonneg C0 (by positivity))
    have h2 : x * 1 ≤ x * (lam : ℝ) ^ E := mul_le_mul_of_nonneg_left p1 x0
    rw [hΔ]
    push_cast
    nlinarith
  refine le_trans ?_ bound
  obtain ⟨a, b⟩ := near
  have a' : (l[i] : ℝ) ≤ i + 1 + Δ := by exact_mod_cast a
  have b' : (i : ℝ) + 1 ≤ l[i] + Δ := by exact_mod_cast b
  rw [abs_le]
  constructor <;> linarith

theorem eps_of_layers (h : SmallPowerLayers) : SmallPowerEps := by
  intro ε ε0
  obtain ⟨D, hD⟩ := exists_nat_gt (2 / ε)
  have DR : (0 : ℝ) < D := lt_trans (by positivity) hD
  have D1 : 1 ≤ D := by exact_mod_cast DR
  obtain ⟨C, E, h⟩ := h D D1
  set δ : ℝ := ε / (2 * (E + 1)) with hδ
  have δ0 : 0 < δ := by positivity
  refine ⟨C * (1 / (δ * Real.log 2) + 1) ^ E, fun V _ G hG n2 => ?_⟩
  obtain ⟨f, hf⟩ := h V G hG n2
  refine ⟨f, ?_⟩
  intro l i hi
  refine (hf i hi).trans ?_
  set n := Fintype.card V with hn
  have nR : (2 : ℝ) ≤ n := by exact_mod_cast n2
  have n1 : (1 : ℝ) ≤ n := by linarith
  have n0 : (0 : ℝ) < n := by linarith
  have l2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have one : (1 : ℝ) ≤ (n : ℝ) ^ δ := Real.one_le_rpow n1 δ0.le
  have clog : (Nat.clog 2 n : ℝ) ≤ (1 / (δ * Real.log 2) + 1) * (n : ℝ) ^ δ := by
    have h1 : (Nat.clog 2 n : ℝ) ≤ Real.logb 2 n + 1 := by
      have := Real.natCeil_logb_natCast 2 n
      rw [show Nat.clog 2 n = ⌈Real.logb 2 (n : ℝ)⌉₊ by exact_mod_cast this.symm]
      exact (Nat.ceil_lt_add_one (Real.logb_nonneg (by norm_num) n1)).le
    have h2 : Real.logb 2 n ≤ (n : ℝ) ^ δ / (δ * Real.log 2) := by
      rw [Real.logb, div_le_div_iff₀ l2 (mul_pos δ0 l2)]
      have := Real.log_le_rpow_div n0.le δ0
      rw [le_div_iff₀ δ0] at this
      nlinarith
    rw [add_mul, one_div_mul_eq_div, one_mul]
    linarith
  have pw : (Nat.clog 2 n : ℝ) ^ E ≤ (1 / (δ * Real.log 2) + 1) ^ E * (n : ℝ) ^ (δ * E) := by
    have := pow_le_pow_left₀ (Nat.cast_nonneg _) clog E
    rwa [mul_pow, ← Real.rpow_mul_natCast n0.le] at this
  have expo_le : (1 : ℝ) / D + δ * E ≤ ε := by
    have h1 : (1 : ℝ) / D ≤ ε / 2 := by
      rw [div_le_div_iff₀ DR (by norm_num)]
      rw [div_lt_iff₀ ε0] at hD
      linarith
    have h2 : δ * E ≤ ε / 2 := by
      rw [hδ, div_mul_eq_mul_div, div_le_div_iff₀ (by positivity) (by norm_num)]
      nlinarith
    linarith
  calc (n : ℝ) ^ ((1 : ℝ) / D) * (C * (Nat.clog 2 n : ℝ) ^ E)
      ≤ (n : ℝ) ^ ((1 : ℝ) / D) * (C * ((1 / (δ * Real.log 2) + 1) ^ E * (n : ℝ) ^ (δ * E))) := by
        exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left pw (Nat.cast_nonneg _))
          (Real.rpow_nonneg n0.le _)
    _ = C * (1 / (δ * Real.log 2) + 1) ^ E * (n : ℝ) ^ ((1 : ℝ) / D + δ * E) := by
        rw [Real.rpow_add n0]; ring
    _ ≤ C * (1 / (δ * Real.log 2) + 1) ^ E * (n : ℝ) ^ ε := by
        refine mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le n1 expo_le) ?_
        positivity

end SmallPower
