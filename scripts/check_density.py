import math

# Let's check the EXACT size of the sum in L-goldbach-b22-prime-exact-offset-exceptional!
#
# Recall:
#   totalValue n (fun x y => logInteriorCut n x y ∧ x + y = n)
#   = I(n, 0) * sum_{x + y = n, x > n^(5/8), y > n^(5/8)} physicalCoefficient(n, x, y)
#
# where n = 2 * p (p prime), and |I(n, 0)| <= 1.
#
# Let's expand physicalCoefficient(n, x, y) for x + y = n = 2*p:
#   physicalCoefficient(n, x, y) =
#     sum_{a in A(n, B1, B2), a.1 = x}
#     sum_{b in A(n, B1, B2), b.1 = y}
#       [gcd(x, y) <= Y^2 and ¬selected(n, a, b)] *
#       sum_{r in marks(n)} sum_{s in marks(n)}
#         [¬near(n, r, s)] *
#         (-mu(a.d) * offMark(n, r, s, a.a1, x / a.a1)) *
#         (-mu(b.d) * offMark(n, s, r, b.b1, y / b.b1))
#
# WAIT A SECOND!
# Look at what happens when we fix r, s in marks(n) (primes in (U, n], ¬(r|n), ¬(s|n), ¬near(n, r, s)):
#   In the x-factor:
#     offMark(n, r, s, a1, x/a1) requires:
#       1) a1 | x, B1 < a1 <= B2, U < x/a1
#       2) r | (x/a1), AND r > D(n, a1) = floor(sqrt(cap(n)/a1)),
#          and ((mu - trunc(mu, D(n, a1))) * 1)(x / (a1 * r)) != 0
#          ==> x / (a1 * r) has a divisor > D(n, a1), so x / (a1 * r) > D(n, a1) !
#          Let m1 = x / (a1 * r). Then x = a1 * r * m1!
#       3) ¬(s | x)
#       4) goodPhysical(n, x): gcd(x, n) <= Y, no square b^2 | x for b > Y.
#
#   In the y-factor:
#     offMark(n, s, r, b1, y/b1) requires:
#       1) b1 | y, B1 < b1 <= B2, U < y/b1
#       2) s | (y/b1), AND s > D(n, b1),
#          and m2 = y / (b1 * s) > D(n, b1)!
#       3) ¬(r | y)
#       4) goodPhysical(n, y)
#
# NOW STOP AND CHECK THE SIZE OF r, s, a1, b1, m1, m2!
#   a1 in (n^(1/4), n^(1/3)]
#   D(n, a1) = sqrt(cap(n)/a1) where cap(n) ~ n^(1/16 + 111/256) = n^(127/256).
#   So D(n, a1) in [n^((127/256 - 1/3)/2), n^((127/256 - 1/4)/2)]
#              = [n^(125/1536), n^(63/512)] ~ [n^0.0814, n^0.1230].
#
#   Since x = a1 * r * m1 <= n:
#     a1 > n^(1/4) = n^0.25
#     r > D(n, a1) >= n^0.0814
#     m1 > D(n, a1) >= n^0.0814
#   So r <= n / (a1 * m1) < n^(1 - 0.25 - 0.0814) = n^0.6686!
#   Even better: a1 * D(n, a1) = sqrt(a1 * cap(n)) > sqrt(n^(1/4) * n^(127/256)) = n^(191/512) ~ n^0.373!
#   So r < n / n^(191/512) = n^(321/512) ~ n^0.627!
#   AND m1 < n^(321/512) ~ n^0.627!
#
# WAIT A SECOND!
# Why is the theorem ONLY for n in `exceptional (2^k)` AND `twicePrime n`?!
# Let's check what `exceptional (2^k)` is!
#   exceptional X = {n in [X, 2X] even : X / (2 * (1 + log X)) <= ‖F n‖}
#
# WAIT A MINUTE!
# Does the proof even NEED `n in exceptional (2^k)`?!
# OR does it hold for ALL `n = 2*p` (or even ALL even `n`), OR does it FAIL for typical `n`?
# Let's check the expected size of `sum_{x+y=n} physicalCoefficient(n, x, y)`!
#
# For a FIXED x:
#   sum_{a1 | x, B1 < a1 <= B2} (-sum_{d | a1, d <= U} mu(d)) * R(n, a1, x / a1)
#   Notice that:
#   1) -sum_{d | a1, d <= U} mu(d) = sum_{d | a1, d > U} mu(d) (for a1 > 1).
#      Its magnitude is bounded by tau(a1), and on average it's O(1) with cancellation!
#   2) R(n, a1, k) = ((mu - trunc(mu, D)) * (Lambda - trunc(Lambda, D)) * 1)(k)
#      = sum_{r | k, r > D} Lambda(r) * sum_{t | (k/r), t > D} mu(t)
#      For k ~ n^(2/3) and D ~ n^0.1, what is the size of R(n, a1, k)?
#      For a typical integer k:
#        sum_{t | m, t > D} mu(t) = -sum_{t | m, t <= D} mu(t) (for m > 1).
#        If m has NO prime factor <= D (i.e. m is D-rough), then sum_{t|m, t<=D} mu(t) = 1!
#        Otherwise it oscillates, with mean 0!
#      And the density of D-rough numbers is ~ 1 / log D ~ 1 / log n!
#      The density of numbers x with a divisor a1 in (B1, B2] is ~ (log B2 - log B1) / ... wait:
#      sum_{B1 < a1 <= B2} 1/a1 = log(B2/B1) = (1/12) log n,
#      weighted by (-sum_{d|a1, d<=U} mu(d)):
#      If a1 is U-rough (density ~ 1/log U ~ 1/log n), then -sum_{d|a1, d<=U} mu(d) = -1!
#      So the density of x with a U-rough divisor a1 in (B1, B2] is O(1)!
#      Then k = x / a1 has a prime factor r > D (weight log r ~ log n) and k/r is D-rough (density ~ 1/log n).
#      So the weight of x is ~ O(1) * (log n) * (1/log n) = O(1)!!
#
# HOLD EVERYTHING!!
# If the weight of EACH x is O(1) (with signs!), then:
#   sum_{x + y = n} weight(x) * weight(y)
#   has n terms, each of size O(1), so:
#   - With NO cancellation, the sum is O(n) (NOT o(n)!)
#   - Wait: why is it o(n) (i.e. <= e * n for ALL e > 0)?!
#   Let's check the signs and the mean of weight(x)!
#   For a U-rough a1, -sum_{d|a1, d<=U} mu(d) = -1.
#   For a D-rough m1 = k/r, sum_{t|m1, t>D} mu(t) = -1 (if m1 > 1).
#   So (-1) * (-1) = +1 > 0!!
#   THE WEIGHT IS POSITIVE ON ROUGH NUMBERS!!
#   Wait: if x = a1 * r * m1 where a1 is U-rough, r is prime > D, m1 is D-rough,
#   then the weight of x is POSITIVE (~ log r) with density ~ 1 / (log n)^2 * (log n) = 1 / log n?
#   Wait: let's compute the EXACT density!
#     a1 in (n^(1/4), n^(1/3)], U-rough (U = n^(1/16)):
#       sum_{a1 in (B1, B2], P^-(a1) > U} 1/a1 ~ (1/12 log n) * (1 / log(n^(1/16))) = (16/12) = 4/3 = O(1)!
#     r prime in (D, n/a1):
#       sum_{r prime} (log r) / r ~ log n!
#     m1 <= n/(a1*r), D-rough (D ~ n^0.1):
#       count of D-rough m1 <= M is ~ M / log D ~ M / (0.1 log n)!
#   Multiply them together:
#     sum_{x <= n} |weight(x)| ~ (4/3) * (log n) * (n / (0.1 log n)) ~ C * n !!
#
#   SO THE L^1 NORM OF weight(x) IS THETA(n)!!
#   WAIT A SECOND!
#   Then for a TYPICAL even n, sum_{x+y=n} weight(x) * weight(y) ~ C * n (POSITIVE, THETA(n))?!
#   NO! Wait: if sum_{x+y=n} weight(x) * weight(y) is THETA(n), how can it be <= e * n for ALL e > 0?!
#
#   LET'S CHECK! There are TWO possibilities:
#   Possibility A: The sum of weight(x) has CANCELLATION (e.g. from non-rough a1 or non-rough m1,
#                  or from ¬selected(n, a, b), or from something else), making it o(n) for ALL n!
#   Possibility B: `exceptional(2^k)` is EMPTY for large k!!
#                  Wait: what is `exceptional(2^k)`?
#                  `n in [2^k, 2^{k+1}] even` such that `‖F n‖ >= 2^k / (2 * (1 + log(2^k)))`!
#                  Wait: F(n) is the B22 minor-arc integral! By B22 conjecture, F(n) = o(n / log n),
#                  so `exceptional(2^k)` is EXPECTED to be empty, OR at least very sparse!
#                  Wait: we DON'T know `exceptional(2^k)` is empty (that's the B22 conjecture itself!).
#                  We only know by Parseval / L^2 that |exceptional(2^k)| <= ...

print("CRITICAL CHECK NEEDED: Is sum_{x+y=n} physicalCoefficient(n, x, y) actually o(n) for all n = 2*p, or Theta(n)?")
print("Let's check the EXACT mean of sum_{d|a1, d>U} mu(d) and sum_{t|m1, t>D} mu(t)!")
