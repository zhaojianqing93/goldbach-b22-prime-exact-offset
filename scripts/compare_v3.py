import math

# Check the EXACT size of the main term + Kloosterman error in the shifted divisor problem:
#   S(A, B; n) = sum_{A * a1' + B * b1' = n, a1' in I1, b1' in I2} 1
# Wait: for FIXED (d1, d2, k1, k2), `A = d1 * k1`, `B = d2 * k2`, `a1' <= n^(1/3)`, `b1' <= n^(1/3)`.
# There are too few solutions for fixed (k1, k2).
#
# Instead, what about the DELTA METHOD (Duke-Friedlander-Iwaniec) or KLOOSTERMAN / DISPERSION
# on:
#   sum_{a1' in I1, b1' in I2} sum_{k1, k2} w(k1) w(k2) 1_{d1*a1'*k1 + d2*b1'*k2 = n} ?!
#
# WAIT A SECOND!!
# Look at the condition:
#   `a1 * k1 + b1 * k2 = n`
#   with `a1, b1 in (n^(1/4), n^(1/3)]`!
# Fix `a1` and `b1` (both in `(n^(1/4), n^(1/3)]`)!
# Then `a1 * k1 ≡ n (mod b1)`, so `k1` lies in a residue class mod `b1 / gcd(a1, b1)`!
# AND `k2 = (n - a1 * k1) / b1`!
# Notice that `k1 = r * m1` and `k2 = s * m2`!
#
# NOW STOP AND CHECK:
#   We have `n = 2 * p`, AND `n ∈ exceptional(2^k)`!
#   Wait: WHY did the author of `L-goldbach-b22-prime-exact-offset-exceptional` state it ONLY for:
#     1) `n ∈ exceptional(2^k)`
#     2) `twicePrime n` (i.e. `n = 2 * p`)
#     3) `x + y = n` (zero offset)
#   AND why did they ALREADY PROVE:
#     - `L-goldbach-b22-prime-dense-nonzero-equivalence` (for `x + y != n`, `n = 2p`, `n ∈ exceptional(2^k)`)
#     - `L-goldbach-b22-prime-dense-products-exceptional-v3` (for `x + y != n`, `n = 2p`, `n ∈ exceptional(2^k)`)
#   Notice that BOTH of those proved tasks are for `n = 2p` and `n ∈ exceptional(2^k)`!
#   Why `n = 2p`?
#   Because in `B22PrimeDenseNonzeroEquivalence`, they expand `x + y ≡ 0 (mod p)` using
#   DIRICHLET CHARACTERS MOD `p` (where `p = n / 2` is PRIME, so `(Z/pZ)^*` is a cyclic group of order `p - 1`
#   and EVERY non-principal character mod `p` is PRIMITIVE!!)!
#   AND look at what `B22PrimeDenseProductsExceptionalV3` says:
#     "1 ∉ S ∧ |S| <= n^(1/6) ∧ ‖block β γ (sum_{ν ∈ (univ.erase 1) \ S} row ... * kernelCoeff ... ν)‖ ≤ e * n"
#   Wait: THAT's why `n = 2p`! For `n = 2p`, `p = n/2` is prime, so they could expand the carry / congruence
#   into Dirichlet characters `ν` mod `p`!
#   AND why `n ∈ exceptional(2^k)`?
#   Because the parent task `L-goldbach-b22-separated-interior-offsets-exceptional` is stated on `exceptional(2^k)`!
#
# NOW WAIT A SECOND!
# In `L-goldbach-b22-prime-exact-offset-exceptional` (OUR TASK, zero offset `x + y = n`):
#   There is NO `kernelCoeff(i + j + c, ν)` (or rather, `kernelCoeff` is just `I(n, 0)` for `x + y = n`!).
#   WAIT A SECOND!!
#   In `B22PrimeDenseProductsExceptionalV3`, for NONZERO offsets `x + y != n`,
#   they had `I(n, x + y - n)` which has a `1 / |x + y - n|` decay, AND they used `ν` (Dirichlet characters mod `p`)
#   to separate `x` and `y`!
#   In OUR task (`x + y = n`), `x + y = 2p` ALREADY MEANS `x ≡ -y (mod p)` AND `x + y = 2p` (carry = 1 or 0)!
#   SO THE EXACT SAME MOD-`p` CHARACTER EXPANSION APPLIES TO `x + y = 2p`:
#     1_{x + y = 2p} = 1_{x ≡ -y (mod p)} * 1_{x + y = 2p}
#                    = (1 / (p - 1)) * sum_{χ mod p} χ(-1) χ(x) conj(χ(y)) * [x < p < y OR y < p < x] !!
#
#   WAIT A SECOND!!
#   Earlier we computed that if we put `|...|` INSIDE `sum_{χ ≠ χ_0}`, we get `O(n * log n)` (losing `log n`).
#   WHAT IF WE DON'T PUT `|...|` INSIDE `sum_{χ ≠ χ_0}`?!
#   Wait: why did `B22PrimeDenseProductsExceptionalV3` SUCCEED in getting `<= e * n` for `x + y != n`?!
#   Because for `x + y != n`, `kernelCoeff(i + j + c, ν)` is the Fourier/Mellin transform of `I(n, h)` at character `ν`,
#   which has `|kernelCoeff(ν)| << 1 / sqrt(p)` (square-root cancellation in the character sum of `I(n, h)`!)!
#   Whereas for `x + y = n`, the kernel is `1_{h = 0} * I(n, 0)`, whose character transform is CONSTANT `= 1` for EVERY `χ`!
#   So for `x + y = n`, there is NO `1 / sqrt(p)` from `kernelCoeff`!
#   Instead, for `x + y = n`, the factor `1 / (p - 1)` is ALREADY `1 / p`, and the sum over `χ` has `p - 1` terms,
#   giving `(1 / (p - 1)) * sum_χ |S_-(χ)| * |S_+(χ)| <= L2(f) = O(n * log n)`!

print("Aha! Now we see the exact difference between x+y!=n (V3) and x+y=n (our task):")
print("  In V3 (x+y!=n), there are ~n nonzero offsets h, and kernelCoeff(ν) gives 1/sqrt(p).")
print("  In our task (x+y=n), there is ONLY 1 offset h=0, so Parseval on mod-p characters gives O(n * log n).")
print("  We need to beat O(n * log n) down to o(n) (saving ONE log n)!")
