import math

# Check the exponent ranges for:
#   x = d1 * a1' * r * t1 * m1'
#   y = d2 * b1' * s * t2 * m2'
#   x + y = n
# where:
#   U = n^(1/16) = n^0.0625
#   B1 = n^(1/4) = n^0.25,  B2 = n^(1/3) = n^0.3333
#   cap = n^(127/256) = n^0.4961
#   D(a) = sqrt(cap / a) in [n^(125/1536), n^(63/512)] = [n^0.0814, n^0.1230]
#   d1 <= U = n^0.0625
#   a1' = a1 / d1 in (n^(3/16), n^(1/3)] = (n^0.1875, n^0.3333]
#   r > D(a1), prime
#   t1 <= D(a1) <= n^0.1230
#   m1' = m1 / t1, where m1 = x / (a1 * r) > D(a1)
#
# Look at the product of the TWO FREE INTEGERS (a1' and m1') in x:
#   a1' * m1' = x / (d1 * r * t1)
#   On the other hand, r * m1 = x / a1 <= n / n^(1/4) = n^(3/4).
#
# Wait: what is the MAXIMUM of (d1 * t1) * (d2 * t2)?
#   d1 * t1 <= U * D(a1) <= n^(1/16 + 63/512) = n^(95/512) = n^0.1855.
#   So (d1 * t1) * (d2 * t2) <= n^(190/512) = n^0.3711 << n^(1/2)!!
#
# NOW WAIT A SECOND!
# Fix d1, d2, t1, t2 (total product <= n^0.3711)!
# Let Q1 = d1 * t1, Q2 = d2 * t2.
# We are summing over:
#   Q1 * a1' * r * m1' + Q2 * b1' * s * m2' = n
# where a1' in (B1/d1, B2/d1], b1' in (B1/d2, B2/d2], r, s primes > D, m1', m2' >= 1.
# Notice that `a1'` and `b1'` are BOTH smooth/free integers in intervals of length >= n^(3/16) = n^0.1875!
#
# Let's check: for FIXED (r, m1', s, m2', Q1, Q2), the equation in (a1', b1') is:
#   (Q1 * r * m1') * a1' + (Q2 * s * m2') * b1' = n.
# Since Q1 * r * m1' = x / a1' ~ n / a1' >= n^(2/3), and a1' <= n^(1/3),
# there is at most 1 solution (a1', b1') — that's too sparse for fixed r,m1',s,m2'.
#
# What about fixing (Q1, Q2, r, s) and summing over (a1', m1', b1', m2')?!
# Then we are counting:
#   (Q1 * r) * (a1' * m1') + (Q2 * s) * (b1' * m2') = n
# This is the shifted divisor sum:
#   sum_{u, v : (Q1*r)*u + (Q2*s)*v = n} d_restricted(u) * d_restricted(v) !
# Wait: Q1 * r * Q2 * s can be > n (if r, s are both > n^(1/2)), so that's only good when r*s is small.
#
# What about the OTHER case: r is LARGE (say r > n^(3/8))?
# Remember: x = a1 * r * m1 <= n, with a1 > n^(1/4), m1 > D(a1) >= n^0.0814!
# So r <= n / (a1 * m1) <= n^(1 - 0.25 - 0.0814) = n^0.6686.
# Even better, a1 * D(a1) = sqrt(a1 * cap) > n^(191/512) = n^0.3730,
# so r <= n / n^0.3730 = n^0.6270!
#
# WAIT A SECOND!!
# Look at `sum_{x + y = n} f(x) * f(y)` again!
# We have NOT yet checked how `exceptional(2^k)` is used in `B22`!
# Let's check the definition of `exceptional(2^k)` in the Lean statement:
#   exceptional X = ((Icc X (2*X)).filter Even).filter (fun n => X / (2 * (1 + log X)) <= ‖F n‖)
# Notice that `exceptional (2^k)` is just a subset of even integers in [2^k, 2^{k+1}].
# There is NO assumption that `n ∈ exceptional(2^k)` gives anything special about `n`
# OTHER than `‖F n‖ >= X / (2 * (1 + log X))` (which is a LOWER bound on `‖F n‖`).
# Wait: why would `‖F n‖ >= X / (2 * (1 + log X))` help prove `‖totalValue(n, x+y=n)‖ <= e * n`?!
# IT WOULDN'T — UNLESS `totalValue(n, x+y=n) <= e * n` holds for ALL even `n = 2*p`!
# (Because `L-goldbach-b22-separated-interior-offsets-exceptional` was stated on `exceptional(2^k)`
# so that its children inherit the hypothesis `n ∈ exceptional(2^k)`!)

print("Exponent check complete:")
print(f"  max(d1*t1) = n^{1/16 + 63/512:.4f}")
print(f"  max(d1*t1*d2*t2) = n^{2*(1/16 + 63/512):.4f}")
print(f"  max(r) = n^{1 - 191/512:.4f}")
