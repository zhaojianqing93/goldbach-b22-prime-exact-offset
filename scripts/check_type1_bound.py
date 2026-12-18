import math

# Check the EXACT size of the inner sum when we fix:
#   d1, t1, r  (on the left)  and  d2, t2, s  (on the right)
# Wait: let Q1 = d1 * t1 * r, Q2 = d2 * t2 * s.
# Earlier we saw:
#   d1 <= n^(1/16) = n^0.0625
#   t1 <= D(a1) <= n^(63/512) = n^0.1230
#   r  is a prime in (D(a1), n^(321/512)] = (n^0.0814, n^0.6270]
#
# Wait: what is the range of `u = a1' * m1'` and `v = b1' * m2'`?
#   u = x / (d1 * t1 * r),  v = y / (d2 * t2 * s).
# If r is LARGE (e.g. r ~ n^0.6), then Q1 = d1 * t1 * r can be ~ n^0.75, so u ~ n^0.25!
# In that case, Q1 * Q2 ~ n^1.5 >> n, so `Q1 * u + Q2 * v = n` is TOO SPARSE to get an asymptotic
# for a SINGLE pair (r, s) — you MUST average over r and s (or use the circle method / dispersion)!
#
# NOW LET'S CHECK THE DISPERSION / BILINEAR EQUATION:
#   Write x = A * u, y = B * v, where we CHOOSE which factors go into A, u and B, v!
#   We have 5 factors on the left:  (d1, a1', r, t1, m1')  with product x ∈ (n^(5/8), n]
#   and 5 factors on the right:     (d2, b1', s, t2, m2')  with product y ∈ (n^(5/8), n].
#   The FREE integer factors (no prime/mu restriction!) are:
#     Left:  a1' ∈ (B1/d1, B2/d1]  (size in [n^(3/16), n^(1/3)])
#            m1' >= 1              (with t1 * m1' > D(d1*a1'))
#     Right: b1' ∈ (B1/d2, B2/d2]  (size in [n^(3/16), n^(1/3)])
#            m2' >= 1              (with t2 * m2' > D(d2*b1'))
#
#   NOW CHECK: What is the size of `m1' = x / (a1 * r * t1)`?
#   Wait: `m1 = t1 * m1'` can be as small as `D(a1) ~ n^0.081`, and `t1` can be as large as `D(a1)`,
#   so `m1'` can be as small as `2`!
#   HOWEVER, `a1' = a1 / d1` is ALWAYS in `(B1/d1, B2/d1]`, so:
#     `a1'` ALWAYS has size `>= n^(1/4 - 1/16) = n^(3/16) = n^0.1875`!!
#   AND `b1' = b1 / d2` ALWAYS has size `>= n^(3/16) = n^0.1875`!!
#
#   HOLD EVERYTHING!!
#   LOOK AT `a1'` AND `b1'`!!
#   Fix `d1, d2` (with `d1, d2 <= n^(1/16)`).
#   Let `w1 = x / a1' = d1 * r * m1` and `w2 = y / b1' = d2 * s * m2`.
#   Then:
#     `w1 * a1' + w2 * b1' = n`
#   where:
#     `a1'` is a COMPLETELY FREE INTEGER in `(B1/d1, B2/d1]` (length `~ B2/d1 >= n^(3/16)`)!
#     `b1'` is a COMPLETELY FREE INTEGER in `(B1/d2, B2/d2]` (length `~ B2/d2 >= n^(3/16)`)!
#   Wait: `a1'` appears inside `D(n, d1 * a1') = floor(sqrt(cap / (d1 * a1')))`!
#   Notice that `D(n, d1 * a1')` is a MONOTONE slowly varying function of `a1'` (we can split `a1'`
#   into short intervals of length `A / (log n)^C` on which `D(n, d1 * a1')` is CONSTANT, or
#   just group by the value of `D = D(n, d1 * a1')`! Since `D <= n^(63/512)`, each value of `D`
#   corresponds to a contiguous interval of `a1'`!).
#
#   WAIT A SECOND!!
#   If we fix `D1 = D(n, a1)` and `D2 = D(n, b1)`, then `a1'` runs over a CONTIGUOUS INTERVAL `I_1`,
#   and `b1'` runs over a CONTIGUOUS INTERVAL `I_2`!
#   AND for fixed `a1'`, `x = a1' * w1` with `w1 = d1 * k1`.
#   WAIT: `a1'` is in `[n^0.1875, n^0.3333]` and `w1` is in `[n^0.2917, n^0.8125]`.
#   What is `sum_{a1' in I_1} e(alpha * d1 * k1 * a1')`?
#   IT IS A GEOMETRIC SERIES!!
#   `min( |I_1|, 1 / ||alpha * d1 * k1|| )`!!
#
#   WAIT A SECOND!!
#   That's the standard Type-I exponential sum!
#   For `f(x) = sum_{a1' in I_1, k1} (weight(k1)) * 1_{x = d1 * a1' * k1}`:
#   On the minor arcs `alpha ∈ W(n)^c`, `f_hat(alpha)` has a POWER SAVING `O(n^(1 - delta))`?
#   Let's check!
#   For `|alpha - a/q| <= 1/(q Q)` with `B2 < q <= Q = n / B2 = n^(2/3)`:
#     `sum_{k1 <= K} |sum_{a1' in I_1} e(alpha * d1 * k1 * a1')|`
#     <= `(K + q) * (A / q + 1) * log n`
#     Here `K = n / (d1 * A)`, `A = B2 / d1`, so:
#     `K * A / q = n / (d1 * q) <= n / B2 = n^(2/3)`!
#     `K = n / (d1 * A) = n / B2 = n^(2/3)`!
#     `q * A / q = A <= n^(1/3)`!
#     `q <= n^(2/3)`!
#   SO FOR EVERY `alpha ∈ W(n)^c`:
#     `|f_hat(alpha)| <= O(n^(2/3) * (log n)^C)`  — A HUGE POWER SAVING OF `n^(1/3)`!!
#
#   HOLD EVERYTHING!! STOP THE PRESSES!!
#   IS THAT TRUE?!
#   Wait: `K * A = n / d1`, `q >= B2 = n^(1/3)`, `q <= n / B2 = n^(2/3)`!
#   Let's check the 4 terms in `(K + q) * (A / q + 1)`:
#     1) `K * A / q <= n / q <= n^(2/3)`
#     2) `K <= n / B1 = n^(3/4)`
#     3) `q * (A / q) = A <= n^(1/3)`
#     4) `q <= n / B2 = n^(2/3)`
#   MAXIMUM OF ALL 4 TERMS IS `n^(3/4)`!!
#   SO `sup_{alpha ∈ W(n)^c} |f_hat(alpha)| <= O(n^(3/4 + eps))`!!
#
#   WAIT A SECOND!!
#   IF `sup_{alpha ∈ W(n)^c} |f_hat(alpha)| <= O(n^(3/4 + eps))`,
#   THEN WHAT ABOUT `int_{W(n)^c} |f_hat(alpha)|^2 d alpha`?!
#   NO! `int_{W(n)^c} |f_hat(alpha)|^2 d alpha` is STILL `<= int_0^1 |f_hat(alpha)|^2 d alpha = Theta(n log n)`!
#   Having a small `L^inf` norm `n^(3/4)` does NOT make the `L^2` norm `int |f_hat|^2` small!
#   (Because `int |f_hat|^2 = sum f(x)^2 = Theta(n log n)` regardless of `sup |f_hat|`!)
#   `L^inf` only helps for the 3RD moment `int |f_hat|^3 <= L^inf * L^2`, NOT the 2ND moment `int f_hat^2 e(-n alpha)`!

print("Checked: sup_{minor} |f_hat(alpha)| <= n^(3/4 + eps),")
print("but for the 2nd moment int_0^1 f_hat(alpha)^2 e(-n alpha) d alpha,")
print("L^inf does NOT directly beat L^2 = Theta(n log n).")
