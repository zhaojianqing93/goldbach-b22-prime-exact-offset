import math

# Now let's check the EXACT heart of the problem!
# After the 4 exact simplifications:
#   1. I(n, 0) in [0, 1] factors out.
#   2. ¬(s|x) and ¬(r|y) are AUTOMATICALLY true when x+y=n and r,s in marks(n).
#   3. gcd(x, n) <= Y is AUTOMATICALLY true for x != p when n = 2*p.
#   4. near(n, r, s) contributes O(n^(21/32 + eps)) = o(n) (power saving).
#
# What remains is:
#   T(n) = sum_{a1, b1 in (B1, B2], ¬selected(a1, b1)}
#            c_U(a1) * c_U(b1) *
#            sum_{x + y = n, x,y > n^(5/8), x != p, a1|x, b1|y}
#              [sqfree_above_Y(x)] * [sqfree_above_Y(y)] *
#              R_marks(n, a1, x / a1) * R_marks(n, b1, y / b1)
#
# WAIT A SECOND!!
# Look at `R_marks(n, a1, k)` where k = x / a1:
#   R_marks(n, a1, k) = sum_{r in marks(n), r | k}
#                         (Lambda - trunc(Lambda, D(n, a1)))(r) *
#                         ((mu - trunc(mu, D(n, a1))) * 1)(k / r)
#
# NOW STOP AND CHECK:
#   What is `((mu - trunc(mu, D)) * 1)(m)`?!
#   By definition of Dirichlet convolution:
#     ((mu - trunc(mu, D)) * 1)(m) = sum_{t | m, t > D} mu(t)
#   For m > 1:
#     sum_{t | m} mu(t) = 0  ==>  sum_{t | m, t > D} mu(t) = -sum_{t | m, t <= D} mu(t).
#
#   NOW EXPAND x = a1 * r * m1, y = b1 * s * m2, with x + y = n!
#   Notice that `¬selected(a1, b1)` means max(a1, b1) > L_sel * min(a1, b1).
#   By symmetry (x <-> y), it suffices to bound the half where a1 * L_sel < b1 (and multiply by 2)!
#
#   WAIT A SECOND!
#   Can we bound T(n) = o(n) for EVERY even n = 2*p (WITHOUT even using `n in exceptional(2^k)`)?
#   LET'S CHECK THE BILINEAR EXPONENTS!
#   We have:
#     a1 * k1 + b1 * k2 = n
#   where:
#     a1 in (n^(1/4), n^(1/3)]
#     b1 in (n^(1/4), n^(1/3)]
#     k1 = r * m1, with r prime > D(n, a1) ~ n^0.1, m1 > D(n, a1) ~ n^0.1
#     k2 = s * m2, with s prime > D(n, b1) ~ n^0.1, m2 > D(n, b1) ~ n^0.1
#
#   WAIT A MINUTE!!
#   Look at the congruence for `x = a1 * k1` and `y = b1 * k2`:
#   Fix `a1` and `m1`? No, if we fix `a1`, `r`, `m1`, then `x` is fixed, so `y = n - x` is fixed.
#   Instead, use the CIRCLE METHOD (or Dirichlet characters / Bombieri-Vinogradov / GRH) on
#     T(n) = sum_{x + y = n} F_1(x) * F_2(y)
#   WAIT:
#   Earlier we noticed:
#     sum_{x <= n} |F(x)| ~ C * n
#     sum_{x <= n} F(x)^2 ~ C * n * log n
#   SO if we just write T(n) = int_0^1 F_hat(alpha)^2 e(-n alpha) d alpha,
#   a pointwise L^2 bound on the minor arcs gives O(n * log n), which is a factor of `log n` TOO BIG!
#
#   HOLD ON! WHY DIDN'T WE USE `n ∈ exceptional(2^k)` YET?!
#   WAIT A SECOND!
#   Even on `n ∈ exceptional(2^k)`, how large is `|exceptional(2^k)|`?
#   By Parseval on `F(n)` (the B22 minor-arc integral):
#     sum_{n in [X, 2X]} |F(n)|^2 <= int_{m} |S_{B22}(alpha)|^4 d alpha
#   Wait: |exceptional(X)| is at most X / (log X)^A (if we have a log saving on the 4th moment),
#   or at most O(X / log X) trivially?
#   Wait: if `exceptional(X)` is non-empty, you STILL need a bound for EVERY `n ∈ exceptional(X)`!
#   An average bound over `n ∈ [X, 2X]` gives `sum_{n ∈ E} |T(n)| <= sqrt(|E|) * sqrt(sum_n |T(n)|^2)`.
#   That only beats `e * n` for a SINGLE `n ∈ E` if `sum_{n ∈ [X, 2X]} |T(n)|^2 <= e^2 * X^2`,
#   which is `int_0^1 |F_hat(alpha)|^4 d alpha <= e^2 * X^2` — FALSE because `|F_hat(alpha)|^4` has L^1 norm >= X^2 * (log X)^C!
#   SO `T(n) = o(n)` CANNOT come from a crude L^2 average over n; it MUST be a POINTWISE bound for n = 2*p
#   (or use a specific property of `n ∈ exceptional(2^k)`).
#
#   NOW STOP AND THINK ABOUT POINTWISE BOUNDS FOR `sum_{x + y = n} F_1(x) F_2(y)`!
#   In `sum_{x + y = n} F_1(x) F_2(y)`:
#     x = a1 * r * m1,  y = b1 * s * m2.
#   We have:
#     a1 * r * m1 + b1 * s * m2 = n.
#   Look at the factor `c_D(m1) = sum_{t | m1, t > D} mu(t)`!
#   NO! Even better: look at `r` (a prime) and `m1` (with `c_D(m1)`):
#   Can we sum over `r` (prime) FIRST, fixing `a1, m1, b1, s, m2`? No, that fixes `r`.
#   Can we sum over `a1, b1`?
#   Fix `r, m1` and `s, m2`: then `a1 * (r*m1) + b1 * (s*m2) = n` is a linear Diophantine equation in `(a1, b1)`!
#   The number of solutions `(a1, b1)` with `a1, b1 <= B2 = n^(1/3)` is at most `n^(1/3) / max(r*m1, s*m2) + 1 <= 2`!
#   Because `r * m1 = x / a1 >= n^(5/8) / n^(1/3) = n^(7/24) ~ n^0.29`, so `n^(1/3) / n^(7/24) = n^(1/24)`!
#
#   WAIT A SECOND!!
#   Look at `x = a1 * k1`, `y = b1 * k2` with `a1 in (n^(1/4), n^(1/3)]`, `b1 in (n^(1/4), n^(1/3)]`:
#   What is `F(x)`?
#     F(x) = sum_{a1 | x, B1 < a1 <= B2} c_U(a1) * R_marks(n, a1, x/a1).
#   We want to bound:
#     sum_{x + y = n} F_1(x) * F_2(y) = o(n) !
#   Look at the shifted convolution problem:
#     sum_{a1 * k1 + b1 * k2 = n} c_U(a1) c_U(b1) R_marks(n, a1, k1) R_marks(n, b1, k2)
#   Fix `a1` and `k1`? No, fix `a1` and `b1`!
#   Wait: `a1 * b1 <= n^(2/3)`!
#   For fixed `a1, b1` with `gcd(a1, b1) = g <= 2` (since `gcd(x, y) <= 2` for `n = 2p`!):
#     a1 * k1 + b1 * k2 = n
#   determines `k1` modulo `b1 / g` (a modulus `<= n^(1/3)`!) and `k2 = (n - a1 * k1) / b1`!
#   WAIT A SECOND! That still couples `k1` and `k2` in `R_marks(n, a1, k1) * R_marks(n, b1, k2)`.
#
#   HOLD ON! What is `R_marks(n, a1, k1)`?!
#   `R_marks(n, a1, k1) = sum_{r | k1, r prime > D} log(r) * c_D(k1 / r)`.
#   It is a CONVOLUTION of `Lambda_{>D}` and `c_D`!
#   In fact, `c_U(a1) * R_marks(n, a1, k1)` is the Type-II Vaughan remainder!
#   Wait: why did `sim_b22.py` give `conv / n = 2.06` (POSITIVE, NOT o(n))?!
#   BECAUSE in `sim_b22.py`, `U = 1`!
#   When `U = 1`, `c_U(a1) = -1` for EVERY `a1`, AND `D = sqrt(cap / a1)` was tiny (D = 1 or 2),
#   so `sum_{t | m, t > D} mu(t)` was `-1` for all `m` with no small prime factors!
#   WAIT A SECOND!
#   Even when `n -> infinity`, what is the SIGN and SIZE of `sum_{x + y = n} F(x) F(y)`?!
#   LET'S CHECK!
#   Earlier I wrote:
#     "If a1 is U-rough, c_U(a1) = -1. If m1 is D-rough, c_D(m1) = -1. So (-1)*(-1) = +1 > 0."
#   WAIT A SECOND!!
#   What is `sum_{a1 <= A} c_U(a1)` for `A = n^(1/3)` and `U = n^(1/16)`?!
#   `c_U(a1) = -sum_{d | a1, d <= U} mu(d)`!
#   Sum over `a1 <= A`:
#     sum_{a1 <= A} c_U(a1) = -sum_{d <= U} mu(d) * floor(A / d)
#                           = -A * sum_{d <= U} mu(d) / d + O(U)
#                           = O(A / (log U)^C) = o(A) !!
#   BECAUSE `sum_{d <= U} mu(d) / d = O(1 / (log U)^C)` (by PNT)!!
#   AND THE SAME FOR `c_D(m1) = -sum_{t | m1, t <= D} mu(t)`!
#   `sum_{m1 <= M} c_D(m1) = -M * sum_{t <= D} mu(t) / t + O(D) = O(M / (log D)^C)`!!
#   YES!! BOTH `c_U(a1)` AND `c_D(m1)` HAVE MEAN ZERO (up to `O((log n)^{-C})` by PNT, or `O(U^{-1/2+eps})` by GRH)!!
#   They are POSITIVE on rough numbers, and NEGATIVE on numbers with 1 small prime factor,
#   cancelling out to 0 in mean!

print("Both c_U and c_D have mean 0 (PNT / GRH)!")
print("Next: check why the task specifies BOTH `twicePrime n` AND `n in exceptional(2^k)`!")
