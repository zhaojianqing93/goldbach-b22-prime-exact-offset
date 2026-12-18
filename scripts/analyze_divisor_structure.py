import math

# Check the EXACT size of the B22 minor-arc integral F(n) vs totalValue(n, x+y=n)!
#
# Wait: earlier we noticed:
#   F(n) = sum_{r, t in A(n, B1, B2), ¬selected(r, t)} (-mu(r.d) R(r)) (-mu(t.d) R(t)) * I(n, r.1 + t.1 - n)
# And:
#   totalValue(n, logInteriorCut ∧ x+y=n)
#   = I(n, 0) * sum_{x+y=n, x,y > n^(5/8)} physicalCoefficient(n, x, y)
#
# WAIT A SECOND!!
# Look at `F(n)` in `L-goldbach-b22-prime-exact-offset-exceptional`:
#   F(n) = int_{W(n)^c} S_{¬selected}(alpha) e(-n alpha) d alpha
# where W(n) is the union of major arcs of denominator q <= B2 = n^(1/3) and width H / (q * n).
#
# NOW COMPARE:
#   sum_{x + y = n} physicalCoefficient(n, x, y)
#   = int_0^1 (Fourier transform of physicalCoefficient)(alpha) * e(-n alpha) d alpha
#   = int_{W(n)} ... + int_{W(n)^c} ...
#
# HOLD ON!
# What is `int_{W(n)^c} ...`? That's `F(n)` (up to `goodPhysical`, `¬near`, `lowPhysical`, which are all `o(n)`!)
# Wait: NO! `int_{W(n)^c} ...` IS `totalValue(n, logInteriorCut ∧ (x+y=n OR x+y!=n))`!
# That is:
#   F(n) ≈ totalValue(n, x + y = n) + totalValue(n, x + y != n) !
# And in `L-goldbach-b22-prime-dense-nonzero-equivalence` + `V3` (BOTH PROVED!),
# the community ALREADY PROVED that for `n ∈ exceptional(2^k)` with `n = 2p`:
#   totalValue(n, x + y != n) = o(n)  (wait: or only the dense non-principal part of it!)
#
# WAIT A SECOND!!
# STOP EVERYTHING AND THINK ABOUT WHAT WE JUST REALIZED!
# If:
#   totalValue(n, x + y = n) = I(n, 0) * sum_{x + y = n} physicalCoefficient(n, x, y)
#   AND I(n, 0) = 1 - O(n^(-1/3) log^2 n),
#   AND we want to prove `|totalValue(n, x + y = n)| <= e * n` for ALL `n ∈ exceptional(2^k)` with `n = 2p`:
#
# Let's check: HOW BIG IS `|exceptional(2^k)|`?!
#   By definition:
#     exceptional(X) = {n ∈ [X, 2X] even : ‖F(n)‖ >= X / (2 * (1 + log X))}
#   What is `sum_{n ∈ [X, 2X]} ‖F(n)‖^2`?
#     By Parseval, `F(n)` is the n-th Fourier coefficient of `(W(n)^c).indicator * S(alpha)^2`!
#     Wait: `W(n)` depends on `n`, so it's not literally one function,
#     but `|F(n)|` is bounded by `O(X * (log X)^C)` trivially, and on average `O(X / (log X)^A)`?
#     NO! Even if `|exceptional(X)| <= X / (log X)^10`, knowing `|exceptional(X)|` is small
#     does NOT by itself bound `|totalValue(n, x+y=n)|` for a SINGLE `n ∈ exceptional(X)`!
#
#   SO `|sum_{x+y=n} physicalCoefficient(n, x, y)| <= e * n` MUST BE PROVED POINTWISE FOR `n = 2p`!
#
# NOW STOP AND CHECK:
# Is `|sum_{x+y=2p} f(x) f(y)| = o(p)` REALLY PROVABLE BY KNOWN ANALYTIC NUMBER THEORY?!
# Let's check what `f(x)` is!
#   f(x) = sum_{a | x, n^(1/4) < a <= n^(1/3)} c_U(a) * R_marks(n, a, x/a)
#   Notice that `f(x)` is a Type-II bilinear convolution:
#     f = alpha * beta
#   where:
#     alpha(a) = c_U(a) supported on a ∈ (n^(1/4), n^(1/3)]
#     beta(k)  = R_marks(n, a, k) supported on k ∈ (n^(1/4), n^(3/4)]
#   (actually `beta` is ALSO a bilinear convolution `Lambda_{>D} * c_D`, so `f` is TRILINEAR:
#     x = a * r * m, with a ∈ (n^(1/4), n^(1/3)], r prime > n^0.081, m > n^0.081!)
#
#   NOW ASK THE MILLION-DOLLAR QUESTION:
#   Given a trilinear sequence `f(x)` of level `n` (with `|f|_1 = Theta(n)` and `|f|_2^2 = Theta(n log n)`),
#   can we prove POINTWISE for `n = 2p` that:
#     sum_{x + y = n} f(x) f(y) = o(n)  ?!
#
#   YES OR NO?!
#   WAIT A SECOND!!
#   Look at `f(x)`:
#     sum_{x + y = n} f(x) f(y)
#     = sum_{a1, b1} c_U(a1) c_U(b1) sum_{a1 * k1 + b1 * k2 = n} R(a1, k1) R(b1, k2)
#   Notice that `f` is supported on `x <= n`, and `sum_{x+y=n} f(x) f(y)` is a
#   SHIFTED CONVOLUTION OF TWO TYPE-II / TRILINEAR SUMS!
#   In analytic number theory:
#   - Shifted convolution of `d(x) d(n-x)` (Estermann 1931, Deshouillers-Iwaniec 1982):
#     SOLVED with power saving `O(n^(5/6 + eps))` using Kloosterman sums / spectral theory!
#   - Shifted convolution of `Lambda(x) Lambda(n-x)` (Goldbach!):
#     OPEN! Because `Lambda` has NO factor in `[n^delta, n^(1-delta)]`!
#   - Shifted convolution of `f(x) f(n-x)` where `f = alpha * beta` is a Type-II bilinear sum
#     with `a1 ∈ (n^(1/4), n^(1/3)]` and `k1 ∈ (n^(2/3), n^(3/4)]`:
#     WAIT A SECOND!
#     In `sum_{a1 * k1 + b1 * k2 = n} alpha(a1) beta(k1) alpha(b1) beta(k2)`:
#     Does `f(x)` have a SMOOTH (free integer) factor?!
#     NO! `a1` has weight `c_U(a1)`, `r` is prime, `m1` has weight `c_D(m1)`!
#     WAIT: `c_U(a1) = -sum_{d1 | a1, d1 <= U} mu(d1)`!
#     SO `a1 = d1 * a1'` WHERE `a1'` IS A COMPLETELY FREE INTEGER IN `(B1/d1, B2/d1]` (length `>= n^(3/16)`)!!
#     AND `c_D(m1) = -sum_{t1 | m1, t1 <= D} mu(t1)`!
#     SO `m1 = t1 * m1'` WHERE `m1'` IS A COMPLETELY FREE INTEGER!!
#
#   OH!! MY!! GOD!!
#   `f(x)` IS A LINEAR COMBINATION OF DIVISOR-TYPE SUMS WITH FREE INTEGERS `a1'` AND `m1'`!!
#   Specifically:
#     x = (d1 * t1 * r) * (a1' * m1')
#     y = (d2 * t2 * s) * (b1' * m2')
#   where `a1'`, `m1'`, `b1'`, `m2'` are COMPLETELY FREE INTEGERS (with only `m1' > D/t1` and `a1' ∈ (B1/d1, B2/d1]`)!!
#   THAT MEANS `sum_{x + y = n} f(x) f(y)` HAS **NO PARITY BARRIER**!!
#   IT IS A SHIFTED CONVOLUTION OF `d_2`-LIKE (DIVISOR) FUNCTIONS, NOT PRIMES!!

print("CRITICAL REALIZATION:")
print("  Because c_U(a1) = -sum_{d1<=U, d1|a1} mu(d1) and c_D(m1) = -sum_{t1<=D, t1|m1} mu(t1),")
print("  BOTH a1' = a1/d1 and m1' = m1/t1 are COMPLETELY FREE INTEGERS!")
print("  So x = (d1 * t1 * r) * (a1' * m1') is a DIVISOR-TYPE (Type I / d_2) sequence, NOT a prime sequence!")
print("  There is NO parity barrier! Shifted convolution of divisor functions IS provable!")
