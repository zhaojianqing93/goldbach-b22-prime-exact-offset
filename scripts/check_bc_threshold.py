import math

# Check the exact analytic toolbox for:
#   T(n) = sum_{a1, b1 in (B1, B2], ¬selected(a1, b1)} c_U(a1) c_U(b1)
#          * sum_{a1 * k1 + b1 * k2 = n} R(a1, k1) R(b1, k2)
# where:
#   n = 2 * p (p prime)
#   U = n^(1/16), B1 = n^(1/4), B2 = n^(1/3)
#   R(a, k) = sum_{r | k, r prime > D(a)} (log r) * c_D(k / r)
#   D(a) = sqrt(cap / a) in [n^0.0814, n^0.1230]
#
# Let's check the EXACT size of the Kloosterman / dispersion / BFI approach!
#
# Approach A: Fix (b1, k2) -> NO, wait: fix y = b1 * k2? No, sum over y first.
# Write T(n) = sum_{a1 in (B1, B2]} c_U(a1) sum_{k1} R(a1, k1) * f(n - a1 * k1)
#            = sum_{d1 <= U} (-mu(d1)) * sum_{a1' in (B1/d1, B2/d1]} sum_{k1} R(d1*a1', k1) f(n - d1*a1'*k1)
#
# Wait: in Approach B (fix k1, k2 and sum over a1', b1'):
#   d1 * k1 * a1' + d2 * k2 * b1' = n
#   Here a1' ~ A1/d1 in [n^(3/16), n^(1/3)], b1' ~ A2/d2 in [n^(3/16), n^(1/3)].
#   The product of lengths is (A1/d1)*(A2/d2) <= n^(2/3) << n.
#   So for fixed (k1, k2), the equation has 0 or 1 solution, NOT many.
#
# Approach C: Keep a1 * k1 = x, and look at the TWO variables on the left:
#   x = a1 * r * m1 = (a1 * m1) * r   OR   (a1 * r) * m1   OR   a1 * (r * m1).
#   Wait: look at the 3 factors of x:
#     a1 in [n^0.25, n^0.333]   (has free divisor a1' = a1/d1 >= n^0.1875)
#     r  in [n^0.081, n^0.627]  (prime)
#     m1 in [n^0.081, n^0.669]  (has free divisor m1' = m1/t1; note m1 can be as small as D ~ n^0.081, in which case m1' = 1!)
#
#   WAIT A SECOND!!
#   What is the size of `q = a1`?!
#   `a1` is in `[n^(1/4), n^(1/3)]`!!
#   And `a1 * k1 = x = n - y`, so `y === n (mod a1)`!!
#   HOLD EVERYTHING!! STOP AND LOOK AT:
#     sum_{a1 ~ A1} c_U(a1) * sum_{k1} R(a1, k1) * f(n - a1 * k1)
#   NO! Even simpler: what if we fix `k1`? No, `k1 ~ n / A1 >= n^(2/3)`.
#   What if we sum over `y` with `y === n (mod a1)`?
#   If we weight by `R(a1, (n - y) / a1)`, that depends on `(n - y) / a1`, NOT just `y === n (mod a1)`!
#
#   WAIT A SECOND!!
#   In `R(a1, k1) = sum_{r | k1, r > D} (log r) * c_D(k1 / r)`:
#   Write `k1 = r * t1 * m1'`. Then `x = (d1 * t1 * r) * (a1' * m1')`.
#   What is the range of `u = a1' * m1'`?
#     a1' >= n^(3/16) = n^0.1875
#     m1' >= 1
#     So u >= n^0.1875 ALWAYS, and u = x / (d1 * t1 * r).
#   Wait: if r is SMALL (say r <= n^(1/3)), then:
#     d1 * t1 * r <= n^(0.0625 + 0.1230 + 0.3333) = n^0.5188.
#     Wait: if r <= n^(1/4), then d1 * t1 * r <= n^0.4355 < n^(1/2)!
#     Then u = a1' * m1' >= n^0.5645 > n^(1/2)!
#     In that regime (r <= n^0.3), Q1 = d1 * t1 * r <= n^0.485 < n^(1/2),
#     so `x === 0 (mod Q1)` is a Type-I / divisor sum of length > n^(1/2)!!
#
#   WHAT ABOUT WHEN r > n^0.3 AND s > n^0.3?!
#   Let's check the size of the remaining factors when r > n^0.3:
#     x = r * (a1 * m1), where a1 * m1 = x / r < n^0.7.
#     Since a1 >= n^0.25 and m1 > D(a1) >= n^0.081,
#     we ALWAYS have a1 * m1 >= n^0.331!
#     So r <= n^0.669 ALWAYS!
#     AND in `x = (a1 * m1) * r`, the variable `v = a1 * m1` lies in `[n^0.331, n^0.70]`
#     and `r` lies in `[n^0.30, n^0.669]`.
#   Now look at `x + y = n` in that regime:
#     v1 * r + v2 * s = n
#     with v1 in [n^0.33, n^0.70], r in [n^0.30, n^0.67],
#          v2 in [n^0.33, n^0.70], s in [n^0.30, n^0.67].
#   WAIT A SECOND!!
#   Even if r, s are COMPLETELY ARBITRARY coefficients (not even primes!),
#   and v1, v2 are weighted by `c_U(a1) c_D(m1)`:
#   In `v1 * r + v2 * s = n`, BOTH `v1` and `v2` have a FREE DIVISOR `a1' >= n^(3/16)`!
#   Wait: `v1 = d1 * t1 * a1' * m1'`, so `x = (d1 * t1 * r * m1') * a1'`.
#   If we put `M = d1 * t1 * r * m1' ~ n / A1 * d1` (up to n^0.81), and `a1' ~ A1/d1` (down to n^0.19),
#   then `x = M * a1'` has M up to n^0.81, a1' down to n^0.19.
#
#   Can we solve `M1 * a1' + M2 * b1' = n` when M1, M2 <= n^0.81 and a1', b1' >= n^0.19?!
#   Let's check the Bettin-Chandee (2018) / Fouvry-Kowalski-Michel / Drappeau bound for
#     sum_{m1 ~ M1, m2 ~ M2} alpha(m1) beta(m2) sum_{m1*a + m2*b = n, a ~ A, b ~ B} 1 !

# Bettin-Chandee (2018) / Kloosterman trilinear bound:
# For M1 * A ~ n and M2 * B ~ n, the number of solutions to m1*a + m2*b = n
# with arbitrary coefficients alpha(m1), beta(m2) has:
#   Main term: sum_{m1, m2} alpha(m1) beta(m2) * (n / (m1 * m2)) * ...
#   Error term (using Weil bound for Kloosterman sums / Deshouillers-Iwaniec):
#   Wait: if alpha(m1) and beta(m2) are ARBITRARY, what is the threshold for A, B?
#   Let's check!
#   Write `m1 * a === n (mod m2)` for `a ~ A`.
#   The modulus is `m2 ~ M2 = n / B`.
#   For `a ~ A` to exceed `M2^(1/2) = (n / B)^(1/2)`, we need:
#     A > (n / B)^(1/2)  <==>  A^2 * B > n!
#   Let's check A^2 * B for our worst case!
#   Worst case: A = a1' >= n^(3/16) = n^0.1875, B = b1' >= n^(3/16) = n^0.1875.
#   Then A^2 * B = n^(9/16) = n^0.5625 << n!!
#   Even with A = n^(1/3), B = n^(1/3), A^2 * B = n^1 (barely borderline)!
#
#   Wait: what if we use `u = a1' * m1'` (both free!) and `v = b1' * m2'` (both free!)?
#   Then A = u = x / (d1 * t1 * r), B = v = y / (d2 * t2 * s).
#   We need A^2 * B > n (or by symmetry A * B > n^(2/3) with DFI/DI?).
#   When r ~ n^0.6 and s ~ n^0.6, A ~ n^0.22 and B ~ n^0.22, so A*B ~ n^0.44 << n^(2/3)!

print("EXPONENT BARRIER CHECK:")
print("Worst case (r, s ~ n^0.6, d1, d2 ~ n^0.0625, t1, t2 ~ n^0.123):")
print("  Free factor u = a1'*m1' can be as small as n^0.1875 (when m1'=1).")
print("  Free factor v = b1'*m2' can be as small as n^0.1875 (when m2'=1).")
print("  Then M1 = n/u ~ n^0.8125, M2 = n/v ~ n^0.8125.")
print("  Wait: in that worst case, r ~ n^0.6 is a PRIME, NOT an arbitrary sequence!")
print("  What is the size of (a1' * r) vs (d1 * t1 * m1')?")
print("    a1' * r ~ n^(0.1875 + 0.6) = n^0.7875.")
print("    Wait: for fixed (d1, t1, m1'), `r` is a PRIME, so we CANNOT use Type-I on r alone without parity barrier!")
