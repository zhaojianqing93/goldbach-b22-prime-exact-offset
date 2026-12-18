import Mathlib.NumberTheory.ArithmeticFunction.VonMangoldt
import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Complex.Log

/-!
# Exact-offset estimate at twice-prime targets for B22

Task: `L-goldbach-b22-prime-exact-offset-exceptional`
Module: `Conjectures.Goldbach.B22PrimeExactOffsetExceptional`
-/

open Finset MeasureTheory
open scoped Classical

namespace Conjectures.Goldbach.B22PrimeExactOffsetExceptional_aux

noncomputable section

/-- At zero offset `x + y = n`, the minor-arc integral kernel `I(n, 0)` has norm at most 1. -/
lemma norm_I_zero_le_one (W : Set ℝ) :
    ‖∫ t in (0 : ℝ)..1, Wᶜ.indicator (fun _ => (1 : ℂ)) t‖ ≤ 1 := by
  have h1 : ∀ t ∈ Set.uIoc (0 : ℝ) 1,
      ‖Wᶜ.indicator (fun _ => (1 : ℂ)) t‖ ≤ (1 : ℝ) := by
    intro t _
    by_cases ht : t ∈ Wᶜ
    · simp [Set.indicator_of_mem ht]
    · simp [Set.indicator_of_notMem ht]
  calc
    ‖∫ t in (0 : ℝ)..1, Wᶜ.indicator (fun _ => (1 : ℂ)) t‖
        ≤ (1 : ℝ) * |(1 : ℝ) - 0| :=
          intervalIntegral.norm_integral_le_of_norm_le_const h1
    _ = 1 := by norm_num

/-- When `x + y = n` and `s` does not divide `n`, `s ∣ y` implies `¬(s ∣ x)`. -/
lemma not_dvd_left_of_add_eq {x y n s : ℕ} (hxy : x + y = n) (hsn : ¬ s ∣ n) (hsy : s ∣ y) :
    ¬ s ∣ x := by
  intro hsx
  exact hsn (hxy ▸ dvd_add hsx hsy)

/-- When `x + y = n` and `r` does not divide `n`, `r ∣ x` implies `¬(r ∣ y)`. -/
lemma not_dvd_right_of_add_eq {x y n r : ℕ} (hxy : x + y = n) (hrn : ¬ r ∣ n) (hrx : r ∣ x) :
    ¬ r ∣ y := by
  intro hry
  exact hrn (hxy ▸ dvd_add hrx hry)

/-- For `n = 2 * p` with `p` prime, `x + y = n`, and `1 ≤ x < n`, `x ≠ p` implies `gcd(x, n) ≤ 2`. -/
lemma gcd_le_two_of_twice_prime {p x : ℕ} (hp : p.Prime) (hx1 : 1 ≤ x) (hxn : x < 2 * p)
    (hxp : x ≠ p) : x.gcd (2 * p) ≤ 2 := by
  have hdiv : x.gcd (2 * p) ∣ 2 * p := Nat.gcd_dvd_right x (2 * p)
  have hcop : ¬ p ∣ x := by
    intro hpx
    obtain ⟨k, hk⟩ := hpx
    have hk0 : k ≠ 0 := by
      intro h0; subst h0; omega
    have hk1 : k ≠ 1 := by
      intro h1; subst h1; omega
    have hk2 : 2 ≤ k := by omega
    have : 2 * p ≤ x := by
      rw [hk]
      nlinarith
    omega
  have hpg : ¬ p ∣ x.gcd (2 * p) := fun h => hcop (h.trans (Nat.gcd_dvd_left x (2 * p)))
  have hcop_pg : Nat.Coprime (x.gcd (2 * p)) p :=
    (hp.coprime_iff_not_dvd.mpr hpg).symm
  have hd2 : x.gcd (2 * p) ∣ 2 := by
    have hdiv' : x.gcd (2 * p) ∣ p * 2 := by
      simpa [mul_comm] using hdiv
    exact hcop_pg.dvd_of_dvd_mul_left hdiv'
  exact Nat.le_of_dvd (by norm_num) hd2

/-- At exact offset `x + y = n`, the `close` predicate `m ≠ n ∧ |m - n| ≤ J` is always false. -/
lemma not_close_self (n J : ℕ) : ¬ (n ≠ n ∧ ((n : ℤ) - (n : ℤ)).natAbs ≤ J) := by
  intro h
  exact h.1 rfl

/-- At exact offset `x + y = n`, the `largeGcd` predicate is always false. -/
lemma not_largeGcd_self (n : ℕ) :
    ¬ (n ≠ n ∧ ⌊(n : ℝ) ^ (3 / 8 : ℝ)⌋₊ < ((n : ℤ) - (n : ℤ)).natAbs.gcd n) := by
  intro h
  exact h.1 rfl

/-- For `n = 2 * p` with `p` prime and `1 ≤ x < 2 * p`, `x + y = 2 * p` implies
`gcd(x, y) = gcd(x, 2 * p)`. -/
lemma gcd_eq_gcd_target {x y n : ℕ} (hxy : x + y = n) : x.gcd y = x.gcd n := by
  rw [← hxy, Nat.gcd_self_add_right]

/-- For coprime positive integers `r, s`, the number of `u₁ ∈ Finset.Icc 1 (n / r)` such that
`s ∣ (n - r * u₁)` is at most `n / (r * s) + 1`. -/
lemma linear_diophantine_card_le {r s n : ℕ} (hr : 0 < r) (hs : 0 < s) (hcop : Nat.Coprime r s) :
    ((Finset.Icc 1 (n / r)).filter (fun u₁ => s ∣ n - r * u₁)).card ≤ n / (r * s) + 1 := by
  classical
  set S := (Finset.Icc 1 (n / r)).filter (fun u₁ => s ∣ n - r * u₁)
  by_cases hS : S.Nonempty
  · let u₀ := S.min' hS
    have hu₀_mem : u₀ ∈ S := Finset.min'_mem S hS
    have hu₀_dvd : s ∣ n - r * u₀ := (Finset.mem_filter.mp hu₀_mem).2
    have hu₀_le : u₀ ≤ n / r := (Finset.mem_Icc.mp (Finset.mem_filter.mp hu₀_mem).1).2
    have hmul₀ : r * u₀ ≤ n := by
      have := Nat.mul_le_mul_left r hu₀_le
      exact this.trans (Nat.mul_div_le n r)
    have hmap : S ⊆ (Finset.range (n / (r * s) + 1)).image (fun k => u₀ + k * s) := by
      intro u hu
      have hu_ge : u₀ ≤ u := Finset.min'_le S u hu
      have hu_dvd : s ∣ n - r * u := (Finset.mem_filter.mp hu).2
      have hu_le : u ≤ n / r := (Finset.mem_Icc.mp (Finset.mem_filter.mp hu).1).2
      have hmul : r * u ≤ n := by
        have := Nat.mul_le_mul_left r hu_le
        exact this.trans (Nat.mul_div_le n r)
      have hdiff : s ∣ r * (u - u₀) := by
        have hsub : (n - r * u₀) - (n - r * u) = r * (u - u₀) := by
          have : r * u₀ ≤ r * u := Nat.mul_le_mul_left r hu_ge
          rw [Nat.mul_sub]
          omega
        rw [← hsub]
        exact Nat.dvd_sub hu₀_dvd hu_dvd
      have hs_dvd : s ∣ u - u₀ := hcop.symm.dvd_of_dvd_mul_left hdiff
      obtain ⟨k, hk⟩ := hs_dvd
      have hku : u = u₀ + k * s := by
        have : u - u₀ = k * s := by simpa [mul_comm] using hk
        omega
      have hk_lt : k < n / (r * s) + 1 := by
        have hk_le : k ≤ n / (r * s) := by
          rw [Nat.le_div_iff_mul_le (Nat.mul_pos hr hs)]
          have : k * (r * s) = r * (k * s) := by ring
          rw [this]
          have : r * (k * s) ≤ r * u := Nat.mul_le_mul_left r (by omega)
          exact this.trans hmul
        omega
      exact Finset.mem_image.mpr ⟨k, Finset.mem_range.mpr hk_lt, hku.symm⟩
    calc
      S.card ≤ ((Finset.range (n / (r * s) + 1)).image (fun k => u₀ + k * s)).card :=
        Finset.card_le_card hmap
      _ ≤ (Finset.range (n / (r * s) + 1)).card := Finset.card_image_le
      _ = n / (r * s) + 1 := Finset.card_range _
  · rw [Finset.not_nonempty_iff_eq_empty.mp hS, Finset.card_empty]
    exact Nat.zero_le _

/-- For `lower ≤ r`, `lower ≤ s`, `r ≠ s`, `r.Prime`, `s.Prime`, `r` and `s` are coprime. -/
lemma coprime_of_prime_ne {r s : ℕ} (hr : r.Prime) (hs : s.Prime) (hne : r ≠ s) :
    Nat.Coprime r s :=
  (Nat.coprime_primes hr hs).mpr hne

/-- The number of `s` with `r ≠ s`, `r ≤ s + radius`, and `s ≤ r + radius` is at most `2 * radius`. -/
lemma card_near_partners_le (r radius : ℕ) :
    ((Finset.Icc (r - radius) (r + radius)).filter (fun s => r ≠ s)).card ≤ 2 * radius := by
  have hsub : (Finset.Icc (r - radius) (r + radius)).filter (fun s => r ≠ s) ⊆
      (Finset.Icc (r - radius) (r + radius)).erase r := by
    intro s hs
    simp only [Finset.mem_filter, Finset.mem_erase] at hs ⊢
    exact ⟨hs.2.symm, hs.1⟩
  have hrmem : r ∈ Finset.Icc (r - radius) (r + radius) := by
    simp only [Finset.mem_Icc]
    omega
  calc
    ((Finset.Icc (r - radius) (r + radius)).filter (fun s => r ≠ s)).card
        ≤ ((Finset.Icc (r - radius) (r + radius)).erase r).card := Finset.card_le_card hsub
    _ = (Finset.Icc (r - radius) (r + radius)).card - 1 := Finset.card_erase_of_mem hrmem
    _ = (r + radius + 1 - (r - radius)) - 1 := by rw [Nat.card_Icc]
    _ ≤ 2 * radius := by omega

/-- Summing `n / (r * s) + 1` over `r ∈ Icc lower upper` and `s` within `radius` of `r`
(with `r ≠ s` and `lower ≤ s`) is bounded by
`(upper - lower + 1) * (2 * radius) * (n / (lower * lower) + 1)`. -/
lemma sum_near_diophantine_bound (n lower upper radius : ℕ) (hlow : 0 < lower) :
    (∑ r ∈ Finset.Icc lower upper,
      ∑ s ∈ (Finset.Icc (r - radius) (r + radius)).filter (fun s => r ≠ s ∧ lower ≤ s),
        (n / (r * s) + 1)) ≤
      (upper + 1 - lower) * (2 * radius) * (n / (lower * lower) + 1) := by
  have hinner : ∀ r ∈ Finset.Icc lower upper,
      (∑ s ∈ (Finset.Icc (r - radius) (r + radius)).filter (fun s => r ≠ s ∧ lower ≤ s),
        (n / (r * s) + 1)) ≤ (2 * radius) * (n / (lower * lower) + 1) := by
    intro r hr
    have hr_ge : lower ≤ r := (Finset.mem_Icc.mp hr).1
    calc
      (∑ s ∈ (Finset.Icc (r - radius) (r + radius)).filter (fun s => r ≠ s ∧ lower ≤ s),
          (n / (r * s) + 1))
          ≤ ∑ _s ∈ (Finset.Icc (r - radius) (r + radius)).filter (fun s => r ≠ s ∧ lower ≤ s),
              (n / (lower * lower) + 1) := by
            apply Finset.sum_le_sum
            intro s hs
            have hs_ge : lower ≤ s := (Finset.mem_filter.mp hs).2.2
            have hmul : lower * lower ≤ r * s := Nat.mul_le_mul hr_ge hs_ge
            exact Nat.add_le_add_right (Nat.div_le_div_left hmul (Nat.mul_pos hlow hlow)) 1
      _ = ((Finset.Icc (r - radius) (r + radius)).filter (fun s => r ≠ s ∧ lower ≤ s)).card *
            (n / (lower * lower) + 1) := by rw [Finset.sum_const, smul_eq_mul]
      _ ≤ ((Finset.Icc (r - radius) (r + radius)).filter (fun s => r ≠ s)).card *
            (n / (lower * lower) + 1) := by
            apply Nat.mul_le_mul_right
            apply Finset.card_le_card
            intro s hs
            simp only [Finset.mem_filter] at hs ⊢
            exact ⟨hs.1, hs.2.1⟩
      _ ≤ (2 * radius) * (n / (lower * lower) + 1) :=
            Nat.mul_le_mul_right _ (card_near_partners_le r radius)
  calc
    (∑ r ∈ Finset.Icc lower upper,
      ∑ s ∈ (Finset.Icc (r - radius) (r + radius)).filter (fun s => r ≠ s ∧ lower ≤ s),
        (n / (r * s) + 1))
        ≤ ∑ _r ∈ Finset.Icc lower upper, ((2 * radius) * (n / (lower * lower) + 1)) :=
          Finset.sum_le_sum hinner
    _ = (Finset.Icc lower upper).card * ((2 * radius) * (n / (lower * lower) + 1)) := by
          rw [Finset.sum_const, smul_eq_mul]
    _ = (upper + 1 - lower) * (2 * radius) * (n / (lower * lower) + 1) := by
          rw [Nat.card_Icc]; ring

/-- For a fixed `b ≥ 1`, the number of `x ∈ Icc 1 n` divisible by `b ^ 2` is at most `n / b ^ 2`. -/
lemma card_dvd_sq_le (n b : ℕ) (hb : 0 < b) :
    ((Finset.Icc 1 n).filter (fun x => b ^ 2 ∣ x)).card ≤ n / b ^ 2 := by
  have hb2 : 0 < b ^ 2 := pow_pos hb 2
  have hsub : (Finset.Icc 1 n).filter (fun x => b ^ 2 ∣ x) ⊆
      (Finset.Icc 1 (n / b ^ 2)).image (fun k => k * b ^ 2) := by
    intro x hx
    simp only [Finset.mem_filter, Finset.mem_Icc] at hx
    obtain ⟨⟨hx1, hxn⟩, hdvd⟩ := hx
    obtain ⟨k, hk⟩ := hdvd
    have hk_eq : x = k * b ^ 2 := by simpa [mul_comm] using hk
    have hk1 : 1 ≤ k := by
      by_contra h
      have hk0 : k = 0 := by omega
      rw [hk0, zero_mul] at hk_eq
      omega
    have hkn : k ≤ n / b ^ 2 := by
      rw [Nat.le_div_iff_mul_le hb2]
      omega
    exact Finset.mem_image.mpr ⟨k, Finset.mem_Icc.mpr ⟨hk1, hkn⟩, hk_eq.symm⟩
  calc
    ((Finset.Icc 1 n).filter (fun x => b ^ 2 ∣ x)).card
        ≤ ((Finset.Icc 1 (n / b ^ 2)).image (fun k => k * b ^ 2)).card := Finset.card_le_card hsub
    _ ≤ (Finset.Icc 1 (n / b ^ 2)).card := Finset.card_image_le
    _ = n / b ^ 2 := by rw [Nat.card_Icc]; exact Nat.add_sub_cancel _ 1

/-- The number of `x ∈ Icc 1 n` having a square divisor `b ^ 2` with `Y < b` is at most
`∑ b ∈ Icc (Y + 1) (Nat.sqrt n), n / b ^ 2`. -/
lemma card_has_large_square_le (n Y : ℕ) :
    ((Finset.Icc 1 n).filter (fun x => ∃ b > Y, b ^ 2 ∣ x)).card ≤
      ∑ b ∈ Finset.Icc (Y + 1) (Nat.sqrt n), n / b ^ 2 := by
  have hsub : (Finset.Icc 1 n).filter (fun x => ∃ b > Y, b ^ 2 ∣ x) ⊆
      (Finset.Icc (Y + 1) (Nat.sqrt n)).biUnion (fun b => (Finset.Icc 1 n).filter (fun x => b ^ 2 ∣ x)) := by
    intro x hx
    simp only [Finset.mem_filter, Finset.mem_Icc, Finset.mem_biUnion] at hx ⊢
    obtain ⟨⟨hx1, hxn⟩, b, hbY, hdvd⟩ := hx
    have hb2_le : b ^ 2 ≤ x := Nat.le_of_dvd (by omega) hdvd
    have hb_le : b ≤ Nat.sqrt n := by
      rw [Nat.le_sqrt]
      have : b * b = b ^ 2 := (pow_two b).symm
      omega
    exact ⟨b, ⟨by omega, hb_le⟩, ⟨hx1, hxn⟩, hdvd⟩
  calc
    ((Finset.Icc 1 n).filter (fun x => ∃ b > Y, b ^ 2 ∣ x)).card
        ≤ ((Finset.Icc (Y + 1) (Nat.sqrt n)).biUnion
            (fun b => (Finset.Icc 1 n).filter (fun x => b ^ 2 ∣ x))).card := Finset.card_le_card hsub
    _ ≤ ∑ b ∈ Finset.Icc (Y + 1) (Nat.sqrt n),
          ((Finset.Icc 1 n).filter (fun x => b ^ 2 ∣ x)).card := Finset.card_biUnion_le
    _ ≤ ∑ b ∈ Finset.Icc (Y + 1) (Nat.sqrt n), n / b ^ 2 := by
          apply Finset.sum_le_sum
          intro b hb
          have hb_pos : 0 < b := by
            have := (Finset.mem_Icc.mp hb).1
            omega
          exact card_dvd_sq_le n b hb_pos

/-- Elementary telescoping bound: for `1 ≤ Y`, `∑ b ∈ Icc (Y + 1) M, (n : ℝ) / (b : ℝ) ^ 2 ≤ n / Y`. -/
lemma sum_inv_sq_tail_le (n Y M : ℕ) (hY : 1 ≤ Y) :
    (∑ b ∈ Finset.Icc (Y + 1) M, ((n : ℝ) / (b : ℝ) ^ 2)) ≤ (n : ℝ) / (Y : ℝ) := by
  have hterm : ∀ b ∈ Finset.Icc (Y + 1) M,
      (n : ℝ) / (b : ℝ) ^ 2 ≤ (n : ℝ) * (1 / ((b : ℝ) - 1) - 1 / (b : ℝ)) := by
    intro b hb
    have hb2 : 2 ≤ b := by
      have := (Finset.mem_Icc.mp hb).1
      omega
    have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
    have hbm1_pos : (0 : ℝ) < (b : ℝ) - 1 := by
      have : (2 : ℝ) ≤ (b : ℝ) := by exact_mod_cast hb2
      linarith
    have h1 : 1 / ((b : ℝ) - 1) - 1 / (b : ℝ) = 1 / (((b : ℝ) - 1) * (b : ℝ)) := by
      field_simp
      ring
    rw [h1, mul_one_div]
    apply div_le_div_of_nonneg_left (Nat.cast_nonneg n) (mul_pos hbm1_pos hb_pos)
    nlinarith
  calc
    (∑ b ∈ Finset.Icc (Y + 1) M, ((n : ℝ) / (b : ℝ) ^ 2))
        ≤ ∑ b ∈ Finset.Icc (Y + 1) M, ((n : ℝ) * (1 / ((b : ℝ) - 1) - 1 / (b : ℝ))) :=
          Finset.sum_le_sum hterm
    _ = (n : ℝ) * ∑ b ∈ Finset.Icc (Y + 1) M, (1 / ((b : ℝ) - 1) - 1 / (b : ℝ)) := by
          rw [← Finset.mul_sum]
    _ ≤ (n : ℝ) * (1 / (Y : ℝ)) := by
          apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg n)
          by_cases hYM : Y + 1 ≤ M
          · have htelesc : ∀ k : ℕ,
                (∑ b ∈ Finset.Icc (Y + 1) (Y + k), (1 / ((b : ℝ) - 1) - 1 / (b : ℝ))) =
                  1 / (Y : ℝ) - 1 / ((Y + k : ℕ) : ℝ) := by
              intro k
              induction k with
              | zero =>
                simp
              | succ k ih =>
                have hsplit : Finset.Icc (Y + 1) (Y + (k + 1)) =
                    insert (Y + k + 1) (Finset.Icc (Y + 1) (Y + k)) := by
                  ext x
                  simp only [Finset.mem_Icc, Finset.mem_insert]
                  omega
                have hnotmem : Y + k + 1 ∉ Finset.Icc (Y + 1) (Y + k) := by
                  simp only [Finset.mem_Icc]
                  omega
                rw [hsplit, Finset.sum_insert hnotmem, ih]
                push_cast
                ring
            have hM : M = Y + (M - Y) := by omega
            rw [hM, htelesc (M - Y)]
            have hpos : (0 : ℝ) ≤ 1 / ((Y + (M - Y) : ℕ) : ℝ) := by positivity
            linarith
          · have hempty : Finset.Icc (Y + 1) M = ∅ := Finset.Icc_eq_empty_of_lt (by omega)
            rw [hempty, Finset.sum_empty]
            positivity
    _ = (n : ℝ) / (Y : ℝ) := by rw [mul_one_div]

/-- Combining `card_has_large_square_le` and `sum_inv_sq_tail_le`: for `1 ≤ Y`, the number of
`x ∈ Icc 1 n` divisible by some `b ^ 2` with `b > Y` is at most `(n : ℝ) / (Y : ℝ)`. -/
lemma card_has_large_square_real_le (n Y : ℕ) (hY : 1 ≤ Y) :
    (((Finset.Icc 1 n).filter (fun x => ∃ b > Y, b ^ 2 ∣ x)).card : ℝ) ≤ (n : ℝ) / (Y : ℝ) := by
  have h1 : (((Finset.Icc 1 n).filter (fun x => ∃ b > Y, b ^ 2 ∣ x)).card : ℝ) ≤
      ((∑ b ∈ Finset.Icc (Y + 1) (Nat.sqrt n), n / b ^ 2 : ℕ) : ℝ) := by
    exact_mod_cast card_has_large_square_le n Y
  calc
    (((Finset.Icc 1 n).filter (fun x => ∃ b > Y, b ^ 2 ∣ x)).card : ℝ)
        ≤ ((∑ b ∈ Finset.Icc (Y + 1) (Nat.sqrt n), n / b ^ 2 : ℕ) : ℝ) := h1
    _ = ∑ b ∈ Finset.Icc (Y + 1) (Nat.sqrt n), ((n / b ^ 2 : ℕ) : ℝ) := by push_cast; rfl
    _ ≤ ∑ b ∈ Finset.Icc (Y + 1) (Nat.sqrt n), ((n : ℝ) / (b : ℝ) ^ 2) := by
          apply Finset.sum_le_sum
          intro b _
          have := Nat.cast_div_le (m := n) (n := b ^ 2) (α := ℝ)
          simpa using this
    _ ≤ (n : ℝ) / (Y : ℝ) := sum_inv_sq_tail_le n Y (Nat.sqrt n) hY

end

end Conjectures.Goldbach.B22PrimeExactOffsetExceptional_aux
