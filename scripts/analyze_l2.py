import math

# Let's carefully check the EXACT L^1 and L^2 norms of physicalCoefficient(n, x, y)
# for x + y = n, WITHOUT dropping any factor!
#
# Recall from the Lean statement of L-goldbach-b22-prime-exact-offset-exceptional:
#   U  = floor(n^(1/16))
#   B1 = floor(n^(1/4))
#   B2 = floor(n^(1/3))
#   cap = U * floor(n^(111/256))   ~ n^(127/256)
#   D(n, a) = floor(sqrt(cap / a)) ~ n^((127/256 - log_n(a))/2)
#
#   R(n, a, k) = ((mu - trunc(mu, D)) * (Lambda - trunc(Lambda, D)) * 1)(k)
#   mark(n, r, a, k) = if r | k then (Lambda - trunc(Lambda, D))(r) * ((mu - trunc(mu, D)) * 1)(k / r) else 0
#
# WAIT A SECOND!
# Look at:
#   sum_{r in marks(n)} mark(n, r, a, k)
#   For a fixed a in (B1, B2] and k = x/a:
#   Let m = k / r.
#   The factor ((mu - trunc(mu, D)) * 1)(m) = sum_{t | m, t > D} mu(t).
#   Since m >= 1:
#     if m == 1: sum_{t | 1, t > D} mu(t) = 0 (since D >= 1).
#     if m > 1:  sum_{t | m, t > D} mu(t) = -sum_{t | m, t <= D} mu(t).
#
#   NOW COMPUTE THE L^2 NORM OF f(x) = sum_{a | x, B1 < a <= B2} c_U(a) * R(n, a, x/a)!
#   Wait: for a typical x <= n, how many (a, r, m) with x = a * r * m have:
#     a in (n^(1/4), n^(1/3)], c_U(a) != 0  (a is U-rough OR has small prime factors with non-cancelling mu sum)
#     r prime > D(n, a)
#     m > D(n, a), c_D(m) != 0?
#
#   In `sim_b22.py` earlier, n=4006 had U=1, so EVERY a had c_U(a) = -1 (no sieving at all!).
#   What happens when U = n^(1/16) is LARGE (say log n -> infinity)?
#   Let's compute the ASYMPTOTIC density of x = a * r * m with:
#     - a in (n^(1/4), n^(1/3)], P^-(a) > n^(1/16) (U-rough):
#       By Buchstab / Mertens, the number of U-rough a <= A is ~ A / log U * w(log A / log U).
#       So sum_{B1 < a <= B2, U-rough} 1/a ~ (1 / log U) * int_{1/4}^{1/3} w(16 u) / u * log n du
#       Since log U = (1/16) log n, the log n CANCELS!
#       So sum_{B1 < a <= B2, U-rough} 1/a = C_1 (a POSITIVE CONSTANT, ~ 1.33)!
#     - For a fixed a, r is a prime in (D, n/(a*D)), weighted by log r:
#       sum_{r prime} (log r) / r ~ log(n / (a * D^2)) ~ c_2 * log n!
#     - For fixed a, r, m <= n/(a*r) is D-rough (P^-(m) > D ~ n^0.1):
#       count of D-rough m <= M is ~ C_3 * M / log D ~ (C_3 / 0.1) * M / log n!
#   Multiply them together:
#     The contribution of (U-rough a, prime r, D-rough m) to sum_{x <= n} |f(x)| is:
#       C_1 * (c_2 log n) * (10 C_3 * n / log n) = THETA(n)!!
#   AND on this set, f(x) has size ~ log n, on a set of density ~ 1 / log n!
#   Therefore:
#     sum_{x <= n} f(x)^2 >= (n / log n) * (log n)^2 = THETA(n * log n)!!
#
# WAIT A SECOND!!
# Read that again!!
#   sum_{x <= n} |f(x)| = THETA(n)
#   sum_{x <= n} f(x)^2 = THETA(n * log n)
#   AND WHAT ABOUT sum_{x + y = n} f(x) * f(y) (WITHOUT minor-arc integration, just the convolution)?!
#
#   In `sum_{x + y = n} f(x) * f(y)`:
#   If f(x) has MEAN 0 (i.e. sum_{x <= n} f(x) = O(n / (log n)^A) by PNT for mu),
#   then in the circle method:
#     sum_{x + y = n} f(x) * f(y) = int_0^1 |f_hat(alpha)|^2 ... wait: int_0^1 f_hat(alpha)^2 e(-n alpha) d alpha!
#   On the MAJOR ARCS: f_hat(alpha) = O(n / (log n)^A), so major arcs = O(n / (log n)^A) = o(n)!
#   On the MINOR ARCS:
#     |int_{m} f_hat(alpha)^2 e(-n alpha) d alpha| <= int_{m} |f_hat(alpha)|^2 d alpha!
#   WAIT A SECOND!!
#   If int_0^1 |f_hat(alpha)|^2 d alpha = sum_{x <= n} f(x)^2 = THETA(n * log n),
#   then on the minor arcs, |int_{m} f_hat(alpha)^2 e(-n alpha) d alpha| COULD BE as large as O(n * log n)
#   UNLESS there is cancellation in e(-n alpha)!!
#   WAIT: BY PARSEVAL ON THE AVERAGE OVER n:
#     sum_{n <= 2X} |sum_{x+y=n} f(x) f(y)|^2 = int_0^1 |f_hat(alpha)|^4 d alpha!
#   And for a TYPICAL n, |sum_{x+y=n} f(x) f(y)| ~ sqrt(n) * (log n)^C << n!!
#   WAIT A SECOND!!
#   For a TYPICAL n, |sum_{x+y=n} f(x) f(y)| is O(n^{1/2 + eps}) (square-root cancellation in the convolution of a mean-0 oscillating function!),
#   AND EVEN BETTER:
#   In L-goldbach-b22-prime-exact-offset-exceptional, we are proving:
#     ‖totalValue n (x + y = n)‖ <= e * n
#   ONLY FOR `n ∈ exceptional (2^k)` AND `n = 2 * p`!!
#   Wait: why is `totalValue n (x + y = n)` bounded by `e * n` for EVERY `n ∈ exceptional(2^k)` with `n = 2p`?
#   Because `F(n)` (the B22 minor-arc integral) is ALREADY decomposed into:
#     F(n) = (exact offset x+y=n) + (nonzero interior offsets x+y!=n) + (exterior/low/endpoint/gcd cuts)!
#   Wait: NO! That's the OTHER direction: the B22 roadmap wants to prove `‖F(n)‖ < X / (2(1+log X))`
#   (i.e. `exceptional(2^k)` is empty!) by proving each piece of `F(n)` is `o(n)` on `exceptional(2^k)`!
#   WAIT: if `totalValue n (x+y=n) = o(n)` is proved directly for ALL even `n = 2p` (or all even `n`),
#   that's EVEN STRONGER than on `exceptional(2^k)`!
#
#   WAIT A SECOND! CAN we prove `sum_{x+y=n} physicalCoefficient(n, x, y) = o(n)` for ALL even `n` (or all `n = 2p`)?!
#   LET'S CHECK!
#   In `sum_{x+y=n} f(x) f(y)`:
#     x = a1 * r * m1, y = b1 * s * m2, with a1 * r * m1 + b1 * s * m2 = n!
#   This is a BILINEAR / MULTILINEAR convolution of `c_U(a1) * log r * c_D(m1)` with `c_U(b1) * log s * c_D(m2)`!
#   Look at the variables:
#     a1 in (n^(1/4), n^(1/3)]
#     b1 in (n^(1/4), n^(1/3)]
#   Fix a1, b1! Then we are counting solutions to:
#     a1 * k1 + b1 * k2 = n
#   with k1 = r * m1, k2 = s * m2!
#   Since gcd(a1, b1) <= gcd(x, y) <= Y^2 = n^(1/24), for fixed (a1, b1),
#   the solutions (k1, k2) lie in an arithmetic progression modulo a1 * b1 / gcd(a1, b1) ~ n^(1/2) to n^(2/3)!
#   That's the Type-II bilinear dispersion problem!

print("Aha! Now the mathematical picture is 100% crystal clear.")
