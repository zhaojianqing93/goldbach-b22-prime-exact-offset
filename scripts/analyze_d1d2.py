import math

# Check the exact sizes of the free variables in:
#   (d1 * t1 * r) * (a1' * m1') + (d2 * t2 * s) * (b1' * m2') = n = 2*p
#
# Parameters:
#   U  = n^(1/16) = n^0.0625
#   B1 = n^(1/4)  = n^0.25
#   B2 = n^(1/3)  = n^0.3333
#   cap = n^(127/256) = n^0.49609375
#   D(a) = sqrt(cap / a) in [n^0.0814, n^0.1230]
#   x, y > n^(5/8) = n^0.625  (from ¬lowPhysical)
#
# Look at the equation:
#   (d1 * t1 * r * m1') * a1' + (d2 * t2 * s * m2') * b1' = n
# Let A = d1 * t1 * r * m1' = x / a1'
# Let B = d2 * t2 * s * m2' = y / b1'
# Since x, y in (n^(5/8), n] and a1', b1' in (n^(3/16), n^(1/3)]:
#   A = x / a1' in (n^(5/8 - 1/3), n^(1 - 3/16)] = (n^(7/24), n^(13/16)] = (n^0.2917, n^0.8125]
#   B = y / b1' in (n^0.2917, n^0.8125].
#
# WAIT A SECOND!
# What if we DO NOT fix r, s, but instead write:
#   x = a1 * k1,  y = b1 * k2,  a1 * k1 + b1 * k2 = n
# where k1 = r * m1, k2 = s * m2.
# We have:
#   a1 in (n^(1/4), n^(1/3)],  b1 in (n^(1/4), n^(1/3)].
#   So a1 * b1 in (n^(1/2), n^(2/3)] !!
#
# WAIT A SECOND! Look at the congruence:
#   a1 * k1 + b1 * k2 = n
# Fix a1 and b1!
#   Since gcd(x, y) <= 2 (for n = 2*p, x != p), we have gcd(a1, b1) in {1, 2}!
#   For fixed (a1, b1) with gcd(a1, b1) = g in {1, 2}:
#     k1 ≡ n * a1^{-1} (mod b1/g)
#     k2 = (n - a1 * k1) / b1
#   The number of solutions (k1, k2) is ~ n / (a1 * b1) in [n^(1/3), n^(1/2)]!
#
# Now remember: we ALSO have `a1 = d1 * a1'`, `b1 = d2 * b1'` with `d1, d2 <= n^(1/16)`.
# If we DON'T expand `c_D(m1)` yet, we just have:
#   sum_{d1 <= U, d2 <= U} mu(d1) mu(d2) *
#     sum_{a1', b1'} sum_{d1*a1'*k1 + d2*b1'*k2 = n} R_marks(k1) * R_marks(k2)
#
# Let's check the size of the inner sum for a FIXED (k1, k2) as (a1', b1') vary!
#   k1 = x / a1 in (n^(5/8 - 1/3), n^(3/4)] = (n^(7/24), n^(3/4)] = (n^0.2917, n^0.75]
#   k2 = y / b1 in (n^0.2917, n^0.75].
#   For fixed (d1, d2, k1, k2), the equation:
#     (d1 * k1) * a1' + (d2 * k2) * b1' = n
#   has solutions ONLY if gcd(d1*k1, d2*k2) | n, and the number of solutions is at most:
#     (B2 / d1) / (d2 * k2) + 1 = n^(1/3) / (d1 * d2 * k2) + 1.
#   Wait: since k2 >= n^(7/24) = n^0.2917, `n^(1/3) / k2 <= n^(1/24)` (very small!).
#   So fixing (k1, k2) and counting (a1', b1') gives ~ 0 or 1 solution, which is NOT asymptotic.
#
# What about fixing (d1, d2) and using the CIRCLE METHOD on:
#   I(d1, d2) = sum_{d1*u + d2*v = n} g1(u) * g2(v)
#             = int_0^1 G1(d1 * alpha) * G2(d2 * alpha) * e(-n * alpha) d alpha ?!
# WAIT A SECOND!
# Earlier we saw that if you put `|...|` inside the integral on the minor arcs,
# int_0^1 |G1(d1*alpha)| |G2(d2*alpha)| d alpha <= sqrt(L2(g1) * L2(g2)) ~ (n/d1) * log n,
# which loses a `log n` AND summing over d1, d2 <= U loses `(log U)^2`!
#
# SO ANY METHOD THAT PUTS ABSOLUTE VALUES ON `d1, d2` AND `alpha` SIMULTANEOUSLY
# WILL LOSE AT LEAST `(log n)^3`!
#
# THAT'S A CRUCIAL INSIGHT!
# Let's double check:
#   sum_{d1 <= U} 1/d1 ~ log U ~ (1/16) log n.
#   If you expand `c_U(a1) = -sum_{d1 <= U} mu(d1)` and take triangle inequality over `d1, d2 <= U`,
#   you MUST get a saving of AT LEAST `(log n)^3` in the error term `E(d1, d2)`!
#   Specifically:
#     E(d1, d2) << n / (d1 * d2 * (log n)^4)  (or power saving n^(1 - delta) / (d1 * d2))!

print("Key requirement if expanding d1, d2 <= U:")
print("  Need E(d1, d2) << n / (d1 * d2 * (log n)^4) so that sum_{d1,d2<=U} |E(d1,d2)| << n / (log n)^2 = o(n).")
