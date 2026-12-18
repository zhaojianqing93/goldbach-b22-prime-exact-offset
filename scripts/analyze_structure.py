import math

# Analyze the exact mathematical structure of L-goldbach-b22-prime-exact-offset-exceptional!
#
# Parameters for n (even, n = 2*p where p is prime, n in exceptional(2^k)):
#   U  = floor(n^(1/16))
#   B1 = floor(n^(1/4))
#   B2 = floor(n^(1/3))
#   H  = 256 * B2 * (log_2(n+2))^2
#   W(n) = union of major arcs |t - a/q| <= H / (q * n), 1 <= q <= B2
#   I(n, h) = integral_{[0,1] \ W(n)} e(h*t) dt
#
# WAIT A SECOND!
# Look at what we are estimating:
#   totalValue n (fun x y => logInteriorCut n x y ∧ x + y = n)
#   = sum_{x, y in [1, n], logInteriorCut n x y, x + y = n} physicalCoefficient(n, x, y) * I(n, x + y - n)
#
# SINCE x + y = n:
#   I(n, x + y - n) = I(n, 0) = measure([0,1] \ W(n)) = 1 - |W(n)| !!
#   Note: 0 <= I(n, 0) <= 1 (a real number independent of x, y!!).
#   SO IT FACTORS OUT OF THE SUM COMPLETELY!!
#
#   totalValue = I(n, 0) * sum_{x + y = n, logInteriorCut n x y} physicalCoefficient(n, x, y) !
#
# Now let's check what physicalCoefficient(n, x, y) is!
#   physicalCoefficient(n, x, y) = sum_{a in A(n, B1, B2), a.1 = x} sum_{b in A(n, B1, B2), b.1 = y} pairWeight(n, a, b)
#
# Wait: what is A(n, B1, B2)?
#   m in range(n+1), a_div | m with B1 < a_div <= B2 and U < m / a_div, d | a_div with d <= U.
#   Here r = (m, a_div, d), so r.1 = m, r.2.1 = a_div, r.2.2 = d.
#   And a.1 = x, b.1 = y, with x + y = n!
#
# Now look at the conditions in logInteriorCut n x y when x + y = n:
#   - closeOffset n n: False (since n != n is False)
#   - lowPhysical n x y: x <= n^(5/8) or y <= n^(5/8) -> negated, so x > n^(5/8) and y > n^(5/8)
#   - endpoint n n: n <= n^(4/5) or n <= n^(4/5) -> negated, trivially true for large n
#   - close n J n: False
#   - largeGcd n n: False
#   So when x + y = n, logInteriorCut n x y is simply:
#     x > floor(n^(5/8)) and y > floor(n^(5/8)) (and n > floor(n^(4/5))).
#
# Now look at pairWeight(n, a, b) where a = (x, a1, d1), b = (y, b1, d2):
#   1) Condition: gcd(x, y) <= Y^2, where Y = floor(n^(1/48)).
#      WAIT A SECOND! Since x + y = n = 2*p (with p prime) and 1 <= x, y <= n-1:
#      gcd(x, y) = gcd(x, x + y) = gcd(x, 2*p)!
#      Since x < 2*p, gcd(x, 2*p) is in {1, 2, p}!
#      If gcd(x, 2*p) = p, then x = p and y = p!
#      For large n, p = n/2 > n^(1/24) = Y^2, so x = y = p is EXCLUDED by gcd(x, y) <= Y^2!
#      And for x != p, gcd(x, y) in {1, 2} <= Y^2!
#   2) Condition: ¬selected n a b, i.e., max(a1, b1) > exp((1 + log n)^(3/50)) * min(a1, b1).
#   3) Sum over r, s in marks(n), where marks(n) = primes in (U, n] not dividing n, with ¬near(n, r, s):
#      (-mu(d1) * offMark(n, r, s, a1, x/a1)) * (-mu(d2) * offMark(n, s, r, b1, y/b1))
#
# WAIT A SECOND!
# Look at what offMark(n, r, s, a1, k) is:
#   k = x / a1.
#   mark(n, r, a1, k) =
#     if r | k then
#       (Lambda - trunc(Lambda, D(n, a1)))(r) * ((mu - trunc(mu, D(n, a1))) * 1)(k / r)
#     else 0.
#   where cap(n) = U * floor(n^(111/256)) ~ n^(1/16 + 111/256) = n^(127/256),
#   and D(n, a1) = floor(sqrt(cap(n) / a1)).
#   Since B1 < a1 <= B2 (i.e. n^(1/4) < a1 <= n^(1/3)):
#     cap(n) / a1 <= n^(127/256 - 1/4) = n^(63/256),
#     so D(n, a1) <= n^(63/512) ~ n^0.123!
#   And r is a prime with r > U = n^(1/16) = n^0.0625, AND (Lambda - trunc(Lambda, D))(r) != 0
#   means r > D(n, a1) and Lambda(r) = log(r)!
#   AND ((mu - trunc(mu, D)) * 1)(k / r) = sum_{t | (k/r), t > D(n, a1)} mu(t)!
#   In particular, for this to be nonzero, k/r must have a divisor > D(n, a1), so k/r > D(n, a1)!
#   WAIT: what is the size of x? x <= n, a1 > n^(1/4), so k = x / a1 < n^(3/4).
#   Also r | k, s | (y/b1), and offMark requires ¬(s | x) and ¬(r | y).
#   AND goodPhysical(n, x) requires gcd(x, n) <= Y and x has no square factor b^2 with b > Y.

print("Key structural observation:")
print("1. Since x + y = n, I(n, x+y-n) = I(n, 0) in [0, 1] factors out completely!")
print("2. The sum is a REAL bilinear convolution over x + y = n = 2*p!")
print("3. Wait: what is the TRIVIAL bound on the sum over x + y = n?")
print("   There are <= n pairs (x, y) with x + y = n.")
print("   If the average weight per x is ~ (log n)^O(1), the trivial bound is n * (log n)^C,")
print("   and we need <= e * n (i.e. o(n), saving all log factors, OR using that n is in exceptional(2^k)!)")
