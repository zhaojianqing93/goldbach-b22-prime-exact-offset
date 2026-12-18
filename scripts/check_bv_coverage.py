import math

# Exact polytope coverage check for:
#   x = a1 * r * m1 = (d1 * a1') * r * (t1 * m1')
#   y = b1 * s * m2 = (d2 * b1') * s * (t2 * m2')
#   x + y = n = 2*p
#
# Parameters:
#   alpha1 = log_n(a1) in [1/4, 1/3] = [0.25, 0.3333]
#   d1 <= n^(1/16) = n^0.0625
#   delta1 = (127/256 - alpha1) / 2 in [0.0814, 0.1230]
#   t1 <= n^delta1
#   rho1 = log_n(r) > delta1
#   mu1  = log_n(m1) > delta1
#   alpha1 + rho1 + mu1 = 1 (taking x ~ n; smaller x > n^(5/8) is strictly easier or similar)
#
# Method 1 (Direct BV on y for modulus q = a1 * r * t1, with m1' free):
#   Requires q <= n^(1/2 - eps)  <==>  alpha1 + rho1 + log_n(t1) < 0.5
#   In the worst case log_n(t1) = delta1, this requires:
#     alpha1 + rho1 + (127/256 - alpha1)/2 < 0.5
#     <==> alpha1/2 + rho1 < 1/2 - 127/512 = 129/512 = 0.25195
#   Since alpha1 >= 0.25, this requires rho1 < 0.127 (almost none of the range, since rho1 > delta1 ~ 0.123)!
#
# Method 2 (Direct BV on y for modulus q = d1 * r * m1, with a1' free):
#   Requires q = x / a1' <= n^(1/2 - eps)  <==>  a1' >= n^(1/2 + eps).
#   IMPOSSIBLE because a1' <= a1 <= B2 = n^(1/3)!
#
# Method 3 (Type-II / Dispersion with modulus a1 in [n^(1/4), n^(1/3)]):
#   Write x = a1 * k1, y = b1 * k2, a1 * k1 + b1 * k2 = n.
#   Here a1 <= n^(1/3) < n^(1/2) ALWAYS!
#   Wait: if we fix a1, k1 is NOT free — k1 has weight R_marks(n, a1, k1)!
#   So a1 | (n - y) alone does NOT evaluate the sum, because we multiply by R_marks(n, a1, (n-y)/a1).
#
# Method 4 (Shifted convolution of divisor-like functions via Kloosterman / Bettin-Chandee):
#   x = (d1 * t1 * r) * (a1' * m1') = Q1 * u1
#   y = (d2 * t2 * s) * (b1' * m2') = Q2 * u2
#   Here u1 = a1' * m1' has divisor-type weight (sum over a1' | u1 in (B1/d1, B2/d1]).
#   For Q1 * u1 + Q2 * u2 = n with arbitrary weights on Q1, Q2:
#   - By Weil / Deshouillers-Iwaniec, if Q1, Q2 are fixed and u1, u2 are divisor functions,
#     we need Q1 * Q2 < n^(1 - eps) (or with averaging over Q1, Q2, still needs u1 * u2 > n^(2/3) or similar).
#   - In our worst case (rho1 ~ 0.60, rho2 ~ 0.60, t1 ~ delta1, t2 ~ delta2):
#     Q1 ~ n^0.80, Q2 ~ n^0.80, u1 ~ n^0.20, u2 ~ n^0.20!
#     Here Q1 * Q2 ~ n^1.60 >> n, and u1 * u2 ~ n^0.40 << n^(2/3)!
#
# Method 5 (What about keeping r, s as PRIMES and using their bilinear/Vaughan structure?):
#   When rho1 ~ 0.60 and rho2 ~ 0.60:
#     x = r * (a1 * m1)  where r ~ n^0.60 is PRIME, and a1*m1 ~ n^0.40
#     y = s * (b1 * m2)  where s ~ n^0.60 is PRIME, and b1*m2 ~ n^0.40
#   The equation is:
#     (a1 * m1) * r + (b1 * m2) * s = 2 * p
#   WAIT A SECOND!!
#   STARE AT THAT EQUATION WHEN a1*m1 ~ n^0.40 AND b1*m2 ~ n^0.40:
#     C1 * r + C2 * s = 2 * p   (r, s primes ~ n^0.60, C1, C2 ~ n^0.40)
#   WITH C1 = a1 * m1 weighted by c_U(a1) * c_D(m1) (which has MEAN ZERO)!
#   WAIT A MINUTE!!
#   In `sum_{C1, C2 ~ n^0.40} alpha(C1) alpha(C2) * sum_{C1*r + C2*s = 2p} (log r)(log s)`:
#   Notice that `C1` and `C2` are BOTH ~ n^0.40, and `r, s` are primes ~ n^0.60!
#   This is a BINARY GOLDBACH-LIKE EQUATION `C1*r + C2*s = 2p` AVERAGED OVER `C1, C2 ~ n^0.40`!
#   AND BECAUSE IT IS AVERAGED OVER `C1, C2 ~ n^0.40` (with `alpha(C1)` having mean 0!),
#   let's check the CIRCLE METHOD for THIS sum:
#     S_large(n) = int_0^1 |sum_{C ~ n^0.40} alpha(C) sum_{r <= n/C} (log r) e(C * r * theta)|^2 e(-2p theta) d theta
#   WAIT: THAT'S JUST THE ORIGINAL CIRCLE METHOD INTEGRAL FOR F(2p)!
#   Because `F(2p)` IS the minor-arc integral of `|sum alpha(C) sum (log r) e(C*r*theta)|^2 e(-2p theta)`!

print("Polytope coverage summary:")
print("  - Method 1 (Direct BV on y with m1' free): only covers rho1 < 0.127.")
print("  - Method 2 (Direct BV on y with a1' free): impossible (a1' <= n^(1/3)).")
print("  - Method 4 (Shifted divisor / Kloosterman): worst case Q1, Q2 ~ n^0.80, u1, u2 ~ n^0.20 (far below threshold).")
print("  - Method 5 (Prime bilinear C1*r + C2*s = 2p): reduces directly back to the B22 minor-arc problem F(2p) = o(p).")
