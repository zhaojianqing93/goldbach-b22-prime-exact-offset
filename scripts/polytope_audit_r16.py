import math

# =============================================================================
# Round 16: Full Polytope & Modern Analytic Toolbox Audit for B22 Exact Offset
# =============================================================================
#
# Bare Core Problem:
#   For n = 2*p (p prime), prove:
#     T(n) = sum_{x + y = 2*p, x, y > n^(5/8)} f(x) * f(y) = o(n)
#   (with ¬selected(a1, b1), i.e., |log(a1/b1)| > (1 + log n)^(3/50)).
#
#   where:
#     f(x) = sum_{a | x, B1 < a <= B2} c_U(a) * R_marks(n, a, x / a)
#     U    = n^(1/16)   (0.0625)
#     B1   = n^(1/4)    (0.2500)
#     B2   = n^(1/3)    (0.3333)
#     cap  = n^(127/256) (0.49609375)
#     D(a) = sqrt(cap / a)  =>  delta(alpha) = (127/256 - alpha) / 2 in [0.08138, 0.12305]
#     c_U(a) = -sum_{d | a, d <= U} mu(d)
#     R_marks(n, a, k) = sum_{r | k, r prime > D(a), r != p} (log r) * c_D(a; k / r)
#     c_D(a; m) = -sum_{t | m, t <= D(a)} mu(t)
#
# Note the EXACT factorization of a term (x, y) with x + y = 2*p:
#   x = a1 * r * m1 = (d1 * a1') * r * (t1 * m1')
#   y = b1 * s * m2 = (d2 * b1') * s * (t2 * m2')
#   with:
#     d1 <= n^(1/16),  t1 <= n^delta(alpha1)
#     d2 <= n^(1/16),  t2 <= n^delta(alpha2)
#     a1' in (B1/d1, B2/d1]  (COMPLETELY FREE INTEGER!)
#     m1' >= 1               (COMPLETELY FREE INTEGER!)
#     b1' in (B1/d2, B2/d2]  (COMPLETELY FREE INTEGER!)
#     m2' >= 1               (COMPLETELY FREE INTEGER!)
#     r > n^delta(alpha1)    (PRIME!)
#     s > n^delta(alpha2)    (PRIME!)
#
# Let's test EVERY modern tool on the (alpha1, rho1, mu1; alpha2, rho2, mu2) polytope!
# Here alpha1 + rho1 + mu1 = 1 (taking x ~ n, y ~ n; smaller x,y > n^(5/8) only helps or is similar).
#
# -----------------------------------------------------------------------------
# TOOL 1: Shifted convolution of two divisor-type functions (or bilinear * smooth)
#         via DFI delta-method / Deshouillers-Iwaniec / Bettin-Chandee / Topacogullari
# -----------------------------------------------------------------------------
# Write:
#   x = Q1 * u1,   y = Q2 * u2,   Q1 * u1 + Q2 * u2 = 2*p
# where u1 = a1' * m1' (divisor-type, length U1 = x / Q1) and Q1 = d1 * t1 * r.
# Wait: we DO NOT have to treat Q1 and Q2 as fixed!
# We are SUMMING over Q1 = d1 * t1 * r and Q2 = d2 * t2 * s!
#
# Case 1A: Treat y as an ARBITRARY sequence (weighted by f(y)), and ONLY use that
#          x = Q1 * a1' * m1' has a smooth variable a1' (or m1')!
#   Wait: if we fix Q1 and m1', then x = (Q1 * m1') * a1', modulus q = Q1 * m1' = x / a1'.
#   Since a1' <= B2 = n^(1/3), q >= n^(2/3). Even averaged over q, y is NOT smooth,
#   so we cannot evaluate sum_{y = 2p (mod q)} f(y) for q ~ n^(2/3) unless f(y) has level > 2/3!
#
# Case 1B: Use BOTH x = (d1*t1*r) * (a1'*m1') AND y = (d2*t2*s) * (b1'*m2')!
#   Look at the equation:
#     (d1 * t1 * r) * a1' * m1' + (d2 * t2 * s) * b1' * m2' = 2*p
#   Notice there are FOUR completely free integer variables: a1', m1', b1', m2'!
#   Let's check the size of the largest free variable on EACH side:
#     Side 1: free variables a1' ~ n^(alpha1 - eps1), m1' ~ n^(mu1 - tau1)
#             where eps1 <= 1/16, tau1 <= delta(alpha1).
#             Product of free variables: u1 = a1' * m1' >= n^(1 - rho1 - 1/16 - delta(alpha1)).
#     Side 2: Product of free variables: u2 = b1' * m2' >= n^(1 - rho2 - 1/16 - delta(alpha2)).
#
#   WAIT A SECOND!! Look at a SINGLE variable on each side:
#     We have:  A * a1' + B * b1' = 2*p   with a1' ~ L1, b1' ~ L2
#     where A = d1 * r * m1 ~ n / L1,  B = d2 * s * m2 ~ n / L2.
#   Wait: for fixed (A, B), the number of solutions to A * a1' + B * b1' = 2*p is:
#     ~ L1 * L2 / n  (if gcd(A, B) = 1 and A*a1' + B*b1' = 2*p is solvable).
#   HOLD ON!! Look at L1 * L2 / n:
#     L1 <= B2 = n^(1/3), L2 <= B2 = n^(1/3)  =>  L1 * L2 <= n^(2/3) << n!
#   So for fixed (A, B), the expected number of solutions is n^(-1/3) << 1!
#   To get >= 1 solution per (A, B) (or to apply Poisson summation cleanly), we need
#   the product of FREE variables on BOTH sides to be > n (or > n^(1/2) with Kloosterman)!
#
#   LET'S CHECK: When is (a1' * m1') * (b1' * m2') > n ?!
#   Let's compute min(log_n(u1 * u2)) across the polytope!

print("=== CHECK 1: Product of FREE variables u1 * u2 = (a1'*m1') * (b1'*m2') ===")
for alpha in [0.25, 0.29, 0.3333]:
    delta = (127/256 - alpha) / 2
    rho_min = delta
    rho_max = 1 - alpha - delta
    u_max = 1 - rho_min - 1/16 - delta
    u_min = 1 - rho_max - 1/16 - delta  # = alpha - 1/16
    print(f"alpha={alpha:.4f}, delta={delta:.4f}: rho in [{rho_min:.4f}, {rho_max:.4f}], "
          f"min_u={u_min:.4f} (at rho_max), max_u={u_max:.4f} (at rho_min)")

print("\n=== CHECK 2: Where does u1 > 1/2 OR u2 > 1/2 hold? ===")
# If u1 = a1' * m1' > n^(1/2 + eps), then Q1 = d1 * t1 * r < n^(1/2 - eps)!
# WAIT A SECOND!!
# If Q1 = d1 * t1 * r < n^(1/2 - eps), then x = Q1 * u1 has u1 = a1' * m1' (a smooth
# divisor-type sequence of length > n^(1/2 + eps)), AND y = b1 * s * m2!
# Even better: when is Q1 < n^(1/2 - eps)?
#   Q1 = d1 * t1 * r <= n^(1/16 + delta(alpha1) + rho1)
#   So Q1 < n^(1/2)  <==>  rho1 < 1/2 - 1/16 - delta(alpha1) = 7/16 - delta(alpha1)
for alpha in [0.25, 0.29, 0.3333]:
    delta = (127/256 - alpha) / 2
    rho_thresh = 7/16 - delta
    rho_max = 1 - alpha - delta
    print(f"alpha={alpha:.4f}: Q1 < n^(1/2) holds for rho1 < {rho_thresh:.4f} (out of [{delta:.4f}, {rho_max:.4f}])")

print("\n=== CHECK 3: What if we DO NOT expand c_D(m1), and use x = (d1*r) * (a1'*m1)? ===")
# Wait: if we keep m1 weighted by c_D(m1), we only save when d1 varies (c_U(a1)),
# so we still need a1' free. Without expanding c_D, m1 is NOT free.
# What if we ONLY expand c_U(a1) on the left (d1 <= n^(1/16)), and keep R(a1, k1) as arbitrary?
# Then x = d1 * a1' * k1. We want cancellation in sum_{d1 <= U} mu(d1) sum_{d1*a1'*k1 + y = 2p} ...
#
# NOW CHECK 4: What if we split r (when rho1 is LARGE, say rho1 > 0.31) using Vaughan/Heath-Brown?
# Suppose rho1 in [0.31, 0.627]. Since r is a PRIME > n^0.31:
#   By Vaughan's identity (with parameter V = n^0.20, say):
#   Lambda(r) = Type I (d <= V, m >= r/V) + Type II (u, v >= V, u*v = r).
#   - In Type I of r: r = d_r * m_r where d_r <= n^0.20 and m_r >= r / n^0.20 is COMPLETELY FREE!
#     Wait: then x = (d1 * t1 * d_r) * (a1' * m1' * m_r)!
#     Look at the modulus Q1' = d1 * t1 * d_r:
#       log_n(Q1') <= 1/16 + 0.123 + 0.20 = 0.3855 < 1/2 !!
#     HOLD EVERYTHING!! STOP THE PRESSES!!
#     In Type I of r, the modulus Q1' = d1 * t1 * d_r is <= n^0.3855 << n^(1/2)!!
#     And the free product a1' * m1' * m_r is >= n^0.6145 >> n^(1/2)!!
#   - What about Type II of r? r = u_r * v_r with u_r, v_r >= V (e.g. V = n^0.15)!
#     WAIT A SECOND!!
#     In Type II of r, x = (d1 * a1') * (u_r * v_r) * (t1 * m1')!
#     We have SIX factors on the left, AND a1' ~ n^[0.1875, 0.333] is STILL COMPLETELY FREE!
#     WAIT: if we use Vaughan on r with V = n^0.15, can we get a Type II bilinear form
#     with EVERY factor in the right range, OR does Type II of r STILL hit parity barrier?
print("\n=== CHECK 4: Vaughan decomposition of r (when rho1 >= 0.31) ===")
print("  - Type I of r (d_r <= V = n^0.20): Q1' = d1*t1*d_r <= n^0.3855 < n^(1/2)! COMPLETELY SOLVABLE BY BV/TYPE-I!")
print("  - Type II of r (r = u_r * v_r, u_r, v_r >= n^0.20): needs bilinear shifted convolution with y!")
