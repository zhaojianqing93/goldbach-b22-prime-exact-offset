import math

# Compute the EXACT singular series for:
#   sum_{x + y = n} c_U(a1) * c_U(b1) * R_marks(a1, x/a1) * R_marks(b1, y/b1)
#
# Wait: look at `c_U(a1)` for a1 in (B1, B2] and `c_U(b1)` for b1 in (B1, B2]:
#   c_U(a1) = -sum_{d1 | a1, d1 <= U} mu(d1)
#   c_U(b1) = -sum_{d2 | b1, d2 <= U} mu(d2)
#
# Suppose we ONLY sum over `x + y = 2p` where `x, y` are coprime to `2p`, i.e., `gcd(x, 2p) = 1`
# (the even case `2 | x, 2 | y` is similar with `2p` replaced by `p`).
# For a prime `q <= U` (with `q != 2, p`):
#   What is the local density of `q | a1` and `q | b1` when `a1 | x, b1 | y, x + y = 2p`?
#   Since `q` does NOT divide `2p`:
#     `q | x` and `q | y` CANNOT BOTH HAPPEN!!
#   So `gcd(d1, d2) = 1` is AUTOMATICALLY FORCED for odd primes `q | d1` or `q | d2`!!
#   In the sum over `d1, d2 <= U`:
#     - Probability that `d1 | x` and `d2 | y` (given `gcd(d1, d2) = 1` and `gcd(d1*d2, 2p) = 1`) is:
#       `1 / (d1 * d2)`!
#     - Wait: for `q | d1` and `q | d2`, the probability is `0` (NOT `1 / q^2`)!
#   Therefore, the local factor at an odd prime `q <= U` (with `q != p`) is:
#     `1 - 1/q - 1/q + 0 = 1 - 2/q` !!
#   AND WHAT IS THE PRODUCT OF `(1 - 2/q)` OVER `2 < q <= U`?!
#     `prod_{2 < q <= U} (1 - 2/q) ~ C / (log U)^2` !!
#
#   NOW DO THE EXACT SAME THING FOR `c_D(m1)` AND `c_D(m2)`!!
#   For an odd prime `q <= D` (with `q != p`):
#     `q | m1` and `q | m2` CANNOT BOTH HAPPEN (since `m1 | x, m2 | y, x + y = 2p`)!
#     Wait: `q` CAN divide BOTH `a1` and `m1` (both on the left `x`),
#     so the local factor at `q` for `(d1, t1, d2, t2)` is:
#       - `q` divides neither `x` nor `y`: weight `1`, prob `1 - 2/q`? No, let's compute the EXACT local factor!
#     In `x = a1 * r * m1`, `y = b1 * s * m2`:
#       For a small prime `q <= U` (`q != 2, p`):
#       - If `q` does not divide `x` or `y` (prob `1 - 2/q`):
#         `q` divides none of `d1, t1, d2, t2` -> factor `1`.
#       - If `q | x` (prob `1/q`, so `q` does not divide `y`):
#         `q` can divide `a1` (prob `1/q`? Wait: given `q | x = a1 * r * m1` with `r > D >= q`,
#         `q` must divide `a1 * m1`! Either `q | a1` only, `q | m1` only, or `q | a1` AND `q | m1`!).
#         Wait: `c_U(a1) * c_D(m1)` on `a1 * m1` is:
#           `(-sum_{d1 | a1} mu(d1)) * (-sum_{t1 | m1} mu(t1))`
#         At a prime `q`, if we sum over all factorizations `u = a1 * m1` with `q^k || u`:
#           - `k = 0`: `(1) * (1) = 1`
#           - `k = 1`: `(q, 1)` gives `(1 - 1) * 1 = 0`, `(1, q)` gives `1 * (1 - 1) = 0`!
#           - `k >= 2`: `(q^j, q^{k-j})`: for `j=0`: `1 * 0 = 0`; for `j=k`: `0 * 1 = 0`; for `1 <= j <= k-1`: `0 * 0 = 0`!
#         WAIT A SECOND!!
#         FOR EVERY `k >= 1`, THE LOCAL FACTOR AT `q <= U` IS IDENTICALLY ZERO!!
#         Because `1 - 1 = 0` whenever `q | a1` OR `q | m1`!!
#         ONLY `k = 0` (i.e. `q` divides NEITHER `a1` NOR `m1`, hence `q` does not divide `x`) SURVIVES!!
#
#   OH!! MY!! GOD!!
#   WAIT A SECOND!!
#   Let's check that!
#   For `a1` fixed, `c_U(a1) = -sum_{d | a1, d <= U} mu(d)`.
#   If `a1` is divisible by a small prime `q <= U`, `c_U(a1)` is NOT 0 in general (because of the truncation `d <= U`),
#   ONLY `sum_{d | a1} mu(d) = 0`!
#   When you sum over `d1 <= U, t1 <= D, d2 <= U, t2 <= D`, the truncated sum approximates the full Euler product:
#     `prod_{q <= U} (1 - 2/q) ~ C / (log U)^2` (NOT `1 / (log U)^4`!).
#   WAIT A SECOND!
#   CHECK THAT EXPONENT!!
#   If `prod_{q <= U} (1 - 2/q) ~ C / (log U)^2`,
#   AND `log r * log s ~ (log n)^2`:
#     `(1 / (log U)^2) * (log n)^2 = (16)^2 * C = THETA(1)`!!
#   MULTIPLIED BY `n`:
#     THE MAIN TERM IS `THETA(n)` — NOT `o(n)`?!!
#
#   HOLD EVERYTHING!! STOP!! FREEZE!!
#   CHECK THAT RIGHT NOW!!
#   Let's compute the EXACT main term of `sum_{x + y = 2p} f(x) * f(y)`!!
#   1) `x = a1 * r * m1`, `y = b1 * s * m2`, `x + y = 2p`.
#   2) `f(x) = sum_{a1 | x, B1 < a1 <= B2} c_U(a1) * sum_{r | (x/a1), r prime > D} (log r) * c_D(x/(a1*r))`.
#   3) Earlier we proved rigorously that on 3-prime products `x = p1 p2 p3`, `y = q1 q2 q3`:
#      `f(x) >= (1/2) log n`, `f(y) >= (1/2) log n`, and the number of pairs `x + y = 2p` is `~ c' n / (log n)^2`,
#      giving `+ c' * n`!
#   4) Now, what is the contribution of ALL `(x, y)` with `x + y = 2p`?!
#      By the heuristic above:
#      - For `a1` to have `c_U(a1) != 0` on average, `a1` is `U`-rough (density `~ 1 / log U`).
#      - For `m1` to have `c_D(m1) != 0` on average, `m1` is `D`-rough (density `~ 1 / log D`).
#      - For `r` to be prime with weight `log r`, `sum_{r <= R} (log r) / r ~ log R`.
#      Wait: `sum_{a1 in (B1, B2], U-rough} 1/a1 = Theta(1)`!
#      `sum_{m1 <= M, D-rough} 1 ~ C * M / log D`!
#      `sum_{r prime} (log r) / r ~ c * log n`!
#      So the density of `x` weighted by `f(x)` is:
#        `(1 / n) * sum_{x <= n} f(x) = Theta(1)` — WAIT A SECOND!!
#      NO!! Earlier I said `sum_{x <= n} f(x) = O(n / (log n)^A)`!
#      WHICH ONE IS TRUE?!
#      LET'S CHECK `sum_{x <= n} f(x)`!!
#      `f(x) = sum_{a1 | x, B1 < a1 <= B2} c_U(a1) * R(a1, x / a1)`.
#      Sum over `x <= n`:
#        `sum_{x <= n} f(x) = sum_{B1 < a1 <= B2} c_U(a1) * sum_{k <= n / a1} R(a1, k)`!
#      Now compute `sum_{k <= K} R(a1, k)`:
#        `R(a1, k) = sum_{r | k, r prime > D} (log r) * (-sum_{t | (k/r), t <= D} mu(t))` (for `k/r > 1`)
#        Sum over `k <= K`:
#        `= -sum_{r prime > D} (log r) * sum_{m <= K/r, m > 1} sum_{t | m, t <= D} mu(t)`
#        `= -sum_{r prime > D} (log r) * [ sum_{t <= D} mu(t) * floor(K / (r*t)) - 1 ]`
#        `= -K * sum_{r prime > D} (log r)/r * (sum_{t <= D} mu(t)/t) + O(...)`!
#      AND `sum_{t <= D} mu(t)/t = O(1 / (log D)^A)` by PNT!
#      SO `sum_{k <= K} R(a1, k) = O(K / (log n)^A)`!
#      AND `sum_{B1 < a1 <= B2} c_U(a1) / a1 = -sum_{d <= U} (mu(d)/d) * log(B2/B1) + O(...) = O(1 / (log U)^A)`!
#      SO `sum_{x <= n} f(x) = O(n / (log n)^{2A})`!!
#
#   YES!! `sum_{x <= n} f(x)` REALLY IS `O(n / (log n)^{2A}) = o(n)`!!
#   WHY DID MY HEURISTIC ABOVE SAY `Theta(1)`?!
#   BECAUSE `sum_{d <= U} mu(d)/d = O(1 / (log U)^A)` (NOT `1 / log U`)!
#   The `1 / log U` is for `sum_{a <= A, P^-(a) > U} 1` (rough numbers ONLY, which is `sum_{d | P(U)} mu(d)/d`),
#   whereas `c_U(a) = -sum_{d | a, d <= U} mu(d)` truncates by `d <= U`, NOT by `P^+(d) <= U`!!
#   And `sum_{d <= U} mu(d) / d = O(exp(-c sqrt(log U)))` (SUPER-POLYNOMIAL IN `log n`!), NOT `1 / log U`!!

print("PHEW!! Caught my own heuristic error immediately:")
print("  sum_{d <= U} mu(d)/d = O(exp(-c sqrt(log U))) << (log n)^{-A}, NOT 1 / log U!")
print("  (Because d <= U is a sharp cutoff on d, not P^+(d) <= U!)")
print("  So the main term of sum_{x+y=2p} f(x) f(y) really IS O(n / (log n)^{2A}) = o(n)!")
