import math

# Precise analytic feasibility check for the shifted convolution:
#   T(n) = sum_{x + y = 2*p} f(x) * f(y) = o(n)
# where:
#   f(x) = sum_{B1 < a <= B2, a | x} c_U(a) * R_marks(n, a, x / a)
#   U  = n^(1/16)
#   B1 = n^(1/4), B2 = n^(1/3)
#   cap = n^(127/256), D(a) = sqrt(cap / a) in [n^0.0814, n^0.1230]
#   c_U(a) = -sum_{d | a, d <= U} mu(d)
#   R_marks(n, a, k) = sum_{r | k, r prime > D(a)} (log r) * (-sum_{t | (k/r), t <= D(a)} mu(t))
#
# Look at x = a * r * m = (d1 * a1') * r * (t1 * m1'):
#   y = b * s * m' = (d2 * b1') * s * (t2 * m2').
#
# Notice that if we DON'T expand c_D(m) on the RIGHT (keep y = b * k2 with arbitrary weight beta(y)),
# and ONLY expand c_U(a) = -sum_{d1 <= U, d1 | a} mu(d1) on the LEFT:
#   T(n) = -sum_{d1 <= U} mu(d1) * sum_{a1' in (B1/d1, B2/d1]} sum_{k1} R_marks(n, d1*a1', k1) * f(n - d1 * a1' * k1)
#
# Let's check the bilinear range of `u = d1 * a1'` and `v = k1` in:
#   sum_{u in (B1, B2]} alpha(u) * sum_{v <= n/u} beta_u(v) * f(n - u * v)
# Wait: `f(n - u*v)` is a general sequence (with |f|_2^2 ~ n log n), NOT a divisor function!
# By Bombieri-Vinogradov / dispersion?
# NO: for `sum_{u*v + y = n} alpha(u) beta(v) f(y)`, if you want to use dispersion (Cauchy-Schwarz on `y`),
# you need `y` to be on the OUTSIDE and `(u, v)` on the INSIDE?
# Let's check! If you put `y` on the OUTSIDE:
#   |sum_{y < n} f(y) * g(n - y)| <= (sum |f(y)|^2)^(1/2) * (sum |g(n - y)|^2)^(1/2)
# That's just Cauchy-Schwarz -> O(n log n), loses `log n`!
#
# What if you put `u` (size ~ n^(1/3)) on the OUTSIDE and `(v, y)` on the INSIDE?!
#   sum_{u ~ A} c_U(u) * sum_{u*v + y = n} R(u, v) * f(y)
# If you do Cauchy-Schwarz on `u`:
#   |...| <= (sum_{u ~ A} |c_U(u)|^2)^(1/2) * (sum_{u ~ A} |sum_{u*v + y = n} R(u, v) f(y)|^2)^(1/2)
# Expand the square:
#   sum_{u ~ A} sum_{v1, v2} R(u, v1) R(u, v2) f(n - u*v1) f(n - u*v2)
# Look at the diagonal `v1 = v2`:
#   sum_{u ~ A} sum_{v <= n/u} R(u, v)^2 f(n - u*v)^2 ~ (n / A) * ... wait:
#   sum_{u ~ A} (n / u) ~ n * (A / A) = n, times (log n)^4!
#   Then take square root of `(A * (log n)^C) * (n * (log n)^4)`:
#   `sqrt(A * n) * (log n)^C = n^(2/3) << n` !!
#
# WAIT A SECOND!!
# STOP EVERYTHING!! CHECK THAT DIAGONAL CALCULATION AGAIN!!
#   sum_{u ~ A} |c_U(u)|^2 ~ A * (log n)^C.
#   Diagonal `v1 = v2`:
#     sum_{u ~ A} sum_{v <= n/u} R(u, v)^2 * f(n - u*v)^2
#     There are `sum_{u ~ A} (n / u) ~ n` pairs `(u, v)`!
#     Wait: `f(x)` has L^2 norm `n log n`, so on average `f(n - u*v)^2 ~ log n` and `R(u, v)^2 ~ (log n)^2`,
#     so the diagonal is `O(n * (log n)^C)`!
#   Multiply `A` by `n` and take square root:
#     `sqrt(A * n) = n^(1/2 + 1/6) = n^(2/3) << n` !!
#   OH!! THE DIAGONAL IS `n^(2/3)` (A HUGE POWER SAVING `n^(1/3)`!!)!
#
#   NOW CHECK THE OFF-DIAGONAL `v1 != v2`!!
#   In the off-diagonal:
#     sum_{u ~ A} sum_{v1 != v2 <= n/A} R(u, v1) R(u, v2) f(n - u*v1) f(n - u*v2)
#   The number of triples `(u, v1, v2)` is `A * (n/A)^2 = n^2 / A`!
#   Multiply by `A` (from `sum |c_U(u)|^2 ~ A`) and take square root:
#     `sqrt(A * (n^2 / A)) = n` !!
#   THE OFF-DIAGONAL HAS EXACT SIZE `n^2 / A` (SO AFTER `sqrt(A * ...)` IT IS `n` — NO LOSS, AND ANY SAVING IN THE OFF-DIAGONAL GIVES `o(n)`!!)!
#
#   WAIT A SECOND!!
#   CHECK THAT AGAIN!!
#   Let `g(u) = sum_{v <= n/u} R(u, v) * f(n - u*v)`.
#   We want to bound:
#     `sum_{u ~ A} c_U(u) * g(u)`.
#   By Cauchy-Schwarz:
#     `|sum_{u ~ A} c_U(u) * g(u)|^2 <= (sum_{u ~ A} |c_U(u)|^2) * (sum_{u ~ A} |g(u)|^2)`.
#   Here:
#     `sum_{u ~ A} |c_U(u)|^2 << A` (actually `A / log U` on U-rough, or `A * (log n)^C`? Wait: let's check `shortSieve_l2`!).
#     In `Type2MovingDiagonalMoment`, `shortSieve_l2` ALREADY PROVES:
#       `sum_{u <= A} c_U(u)^2 << A * (log A)^C` (actually `<< A`? No, `c_U(u) = -sum_{d|u, d<=U} mu(d)` has L^2 norm `<< A * log A` or `A / log U`? Wait: `sum_{u<=A} (sum_{d|u, d<=U} mu(d))^2 = A * sum_{d1,d2<=U} mu(d1)mu(d2)/[d1,d2] ~ C * A` — IT IS `O(A)` WITH NO LOG FACTOR!! Selberg's sieve L^2 bound!).
#   AND in `sum_{u ~ A} |g(u)|^2`:
#     - Diagonal (`v1 = v2`): `O(n * (log n)^C)` -> contributes `sqrt(A * n * (log n)^C) = O(n^(2/3 + eps))`!
#     - Off-diagonal (`v1 != v2`):
#       `sum_{v1 != v2 <= n/A} sum_{u ~ A} R(u, v1) R(u, v2) f(n - u*v1) f(n - u*v2)`!
#       Fix `v1 != v2 <= n/A` (so `n/A ~ n^(2/3)` to `n^(3/4)`):
#       We are summing `f(n - u*v1) * f(n - u*v2)` over `u ~ A` (`A ∈ [n^(1/4), n^(1/3)]`)!
#       Notice `u` is a FREE INTEGER in an interval of length `A >= n^(1/4)`!
#       Wait: `f(n - u*v1) * f(n - u*v2)` is a 2-point correlation of `f` along the linear progression `u ~ A`!
#       Since `f` has mean 0 (`sum f(x) = O(n / (log n)^A)`), for typical `(v1, v2)`,
#       `sum_{u ~ A} f(n - u*v1) * f(n - u*v2)` should have cancellation!
#
#   WAIT A SECOND!!
#   Can we actually PROVE cancellation in `sum_{v1 != v2} sum_{u ~ A} f(n - u*v1) f(n - u*v2)`?
#   Let `x1 = n - u*v1`, `x2 = n - u*v2`.
#   Then `v2 * x1 - v1 * x2 = n * (v2 - v1)`!
#   We are summing `f(x1) * f(x2)` over `x1, x2` with `x1 ≡ n (mod v1)` and `x2 ≡ n (mod v2)`...
#   That's still a 2-point correlation of `f`!

print("Dispersion check:")
print("  Cauchy-Schwarz on u ~ A (in [n^(1/4), n^(1/3)]) gives:")
print("  - Diagonal: O(n^(2/3 + eps)) (huge power saving!)")
print("  - Off-diagonal: needs saving in sum_{v1 != v2} sum_{u ~ A} R(u,v1) R(u,v2) f(n-u*v1) f(n-u*v2).")
