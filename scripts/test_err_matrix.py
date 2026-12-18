import math
import numpy as np

# =============================================================================
# Round 24: Deep Audit of Tr(K^4) Analytic Feasibility
# Question: Can we PROVE Tr(K_alpha^4) << C^4 / (log n)^20 (or C^{4-delta})
# using known analytic number theory (Kloosterman / DFI / spectral / dispersion)?
# =============================================================================
#
# Recall:
#   Tr(K^4) = sum_{s1, s2 in [R, 2R]} M(s1, s2)^2
#   M(s1, s2) = sum_{r in [R, 2R]} sum_{C1*r + C2*s1 = n, C3*r + C4*s2 = n} a(C1)a(C2)a(C3)a(C4)
#
# Wait: let's expand M(s1, s2) in TWO ways and check the exact modulus vs length!
#
# WAY 1 (Fix s1 != s2, sum over r, C1, C2, C3, C4):
#   C1*r + C2*s1 = n
#   C3*r + C4*s2 = n
#   Eliminate r:
#     C3*(n - C2*s1) = C1*(n - C4*s2)  AND  C1 | (n - C2*s1)
#   Number of solutions (C1,C2,C3,C4,r) for fixed (s1,s2) is ~ C^2 / R ~ n^0.20.
#   Wait: in Tr(K^4), we sum M(s1, s2)^2 over s1, s2 ~ R (R^2 ~ n^1.20 pairs).
#
# WAY 2 (Look at the 4-cycle directly, or fix (C1,C2,C3,C4) and sum over r, s1, s2!):
#   WAIT A SECOND!!
#   Let's expand Tr(K^4) = sum_{r1, r2, s1, s2} K(r1,s1) K(r1,s2) K(r2,s1) K(r2,s2)
#   by writing:
#     K(r, s) = sum_{C1*r + C2*s = n} a(C1) a(C2)
#   Can we bound ||K_alpha||_op WITHOUT going all the way to Tr(K^4)?
#   Wait: what about Tr(K^{2m}) for ANY m >= 2?
#   Or what about splitting alpha(C) = sum_{d <= U} mu(d) * 1_{d | a} * ...?
#
# WAIT A SECOND!! STOP EVERYTHING!!
# Look at:
#   K_alpha(r, s) = sum_{a1*m1*r + b1*m2*s = n} c_U(a1) c_D(m1) c_U(b1) c_D(m2)
# Expand c_U(a1) = -sum_{d1 <= U, d1 | a1} mu(d1) and c_U(b1) = -sum_{d2 <= U, d2 | b1} mu(d2)!
#   K_alpha(r, s) = sum_{d1 <= U, d2 <= U} mu(d1) mu(d2) * K^{(d1, d2)}(r, s)
# where:
#   K^{(d1, d2)}(r, s) = sum_{d1*a1'*m1*r + d2*b1'*m2*s = n} c_D(m1) c_D(m2)
# Wait: in K^{(d1, d2)}(r, s), we CANNOT take triangle inequality over d1, d2
# BEFORE subtracting the main term of K^{(d1, d2)}(r, s)!
# Because each K^{(d1, d2)}(r, s) has operator norm ~ C / (d1 * d2)!
#
# WAIT A SECOND!! READ THAT AGAIN!!
# WHAT IF WE SUBTRACT THE MAIN TERM OF K^{(d1, d2)}(r, s) BEFORE TAKING TRIANGLE INEQUALITY?!
# Let K^{(d1, d2)}(r, s) = Main^{(d1, d2)}(r, s) + Err^{(d1, d2)}(r, s)!
# 1) When we sum mu(d1) mu(d2) * Main^{(d1, d2)}(r, s) over d1, d2 <= U:
#    The main terms CANCEL by sum_{d <= U} mu(d)/d = O(exp(-c sqrt(log U))) << (log n)^{-A}!!
# 2) For the error matrices Err^{(d1, d2)}(r, s), we CAN take triangle inequality:
#    || sum_{d1, d2 <= U} mu(d1) mu(d2) Err^{(d1, d2)} ||_op
#      <= sum_{d1, d2 <= U} || Err^{(d1, d2)} ||_op !!
#
# HOLD EVERYTHING!! STOP AND CHECK THIS!!
# What is || Err^{(d1, d2)} ||_op for a SINGLE (d1, d2) with d1, d2 <= U = n^(1/16)?!
# Let's check the size of Err^{(1, 1)} = K_1 - Main_1 (the UNWEIGHTED integer matrix K_1 minus its rank-1 main term)!!
# Earlier we saw for K_1 (all-1 weight, no Mobius at all!!):
#   lambda_1(K_1) ~ C
#   |lambda_2(K_1)| ~ sqrt(C) !!
# WAIT A SECOND!!
# If || K^{(d1, d2)} - Main^{(d1, d2)} ||_op <= C / (d1 * d2 * (log n)^A) (OR EVEN C^{1-delta} / (d1*d2)!!),
# THEN:
#   sum_{d1, d2 <= U} || Err^{(d1, d2)} ||_op
#     <= C / (log n)^A * (sum_{d <= U} 1/d)^2
#      = C / (log n)^{A - 2} = o(C / log n) !!
#
# OH!! MY!! GOD!! STOP EVERYTHING AND TEST THIS NUMERICALLY RIGHT NOW!!
# Test: For K^{(1, 1)}(r, s) = #{(c1, c2) in [C, 2C]^2 : c1*r + c2*s = 2p},
# what is the EXACT main term Main(r, s), and what is || K^{(1,1)} - Main ||_op?!

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

for p in [2003, 5003, 10007, 20011]:
    n = 2 * p
    C_lo = int(0.7 * (n ** 0.40))
    C_hi = int(1.4 * (n ** 0.40))
    R_lo = max(2, int((n / 3) / C_hi))
    R_hi = int((2 * n / 3) / C_lo)
    R_len = R_hi - R_lo + 1
    C_len = C_hi - C_lo + 1

    # Restrict to ODD r, s (since primes > 2 are all odd!)
    odds = [r for r in range(R_lo, R_hi + 1) if r % 2 == 1]
    M = len(odds)
    idx_of = {r: i for i, r in enumerate(odds)}

    K = np.zeros((M, M), dtype=np.float64)
    Main = np.zeros((M, M), dtype=np.float64)

    for i, r in enumerate(odds):
        for c1 in range(C_lo, C_hi + 1):
            x = c1 * r
            if x >= n:
                break
            y = n - x
            c2_lo = max(C_lo, (y + R_hi - 1) // R_hi)
            c2_hi = min(C_hi, y // R_lo)
            if c2_lo > c2_hi:
                continue
            for c2 in range(c2_lo, c2_hi + 1):
                if y % c2 == 0:
                    s = y // c2
                    if s in idx_of:
                        K[i, idx_of[s]] += 1.0

    # Exact continuous main term for #{(c1, c2) in [C_lo, C_hi]^2 : c1*r + c2*s = n}:
    # For coprime odd r, s: solutions are spaced by s in c1 (step = s/g where g = gcd(r,s)).
    # Interval of c1 where c1 in [C_lo, C_hi] and (n - c1*r)/s in [C_lo, C_hi]:
    #   c1_min = max(C_lo, (n - C_hi * s) / r)
    #   c1_max = min(C_hi, (n - C_lo * s) / r)
    # Length L(r, s) = max(0, c1_max - c1_min).
    # Density of solutions: g / s if g | n, else 0! Wait: since n = 2*p and r, s are odd < p,
    # g = gcd(r, s) divides n = 2*p iff g = 1!
    # So Main(r, s) = 1_{gcd(r,s)=1} * L(r, s) / s!
    for i, r in enumerate(odds):
        for j, s in enumerate(odds):
            if gcd(r, s) == 1:
                c1_min = max(C_lo, (n - C_hi * s) / r)
                c1_max = min(C_hi, (n - C_lo * s) / r)
                if c1_max > c1_min:
                    Main[i, j] = (c1_max - c1_min) / s

    Err = K - Main
    ev_K = np.linalg.eigvalsh(K)
    ev_E = np.linalg.eigvalsh(Err)
    op_K = max(abs(ev_K[0]), abs(ev_K[-1]))
    op_E = max(abs(ev_E[0]), abs(ev_E[-1]))
    tr4_E = float(np.sum((Err @ Err) ** 2))
    print(f"p={p:5d} M={M:3d} C={C_len:2d} (sqrtC={math.sqrt(C_len):.2f}) | op(K)={op_K:5.2f} op(Err)={op_E:5.2f} | op(Err)/C={op_E/C_len:.4f} op(Err)/sqrtC={op_E/math.sqrt(C_len):.3f} | Tr(Err^4)^(1/4)/C={(tr4_E**0.25)/C_len:.4f}")
