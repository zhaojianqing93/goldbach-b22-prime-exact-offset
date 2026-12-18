import math

# =============================================================================
# Round 27: EXACT Exponent Check of Bettin-Chandee (2018) Corollary 1
# applied to: d1 * a1' * k1 + d2 * b1' * k2 = n
#   m1 = a1' ~ A/d1,   m2 = b1' ~ B/d2  (smooth weights f, g)
#   n2 = d1*k1 ~ d1*n/A,  n1 = d2*k2 ~ d2*n/B  (arbitrary weights beta, alpha)
#   ||alpha||_2 ~ sqrt(n/B),  ||beta||_2 ~ sqrt(n/A)
#   R = M1*N2/(M2*N1) + M2*N1/(M1*N2) ~ 1
#   BC Cor 1 error = ||alpha||_2 * ||beta||_2 * (N1*N2)^(7/20) * (N1+N2)^(1/4 + eps)
#   We need error << n / (d1 * d2)  (so summing over d1, d2 <= U gives o(n)!)
# =============================================================================

print("=== Bettin-Chandee (2018) Corollary 1 Exponent Check ===")
for a_exp, b_exp in [(0.25, 0.25), (0.25, 1/3), (1/3, 1/3)]:
    for u_exp in [0.0, 1/32, 1/16]:
        # N1 = d2 * n / B, N2 = d1 * n / A
        n1 = u_exp + 1.0 - b_exp
        n2 = u_exp + 1.0 - a_exp
        l2_prod = 0.5 * (1.0 - b_exp) + 0.5 * (1.0 - a_exp)
        err_bc = l2_prod + (7/20) * (n1 + n2) + (1/4) * max(n1, n2)
        target = 1.0 - 2 * u_exp
        # Also check DFI (1995): 3/8 and 11/48
        err_dfi = l2_prod + (3/8) * (n1 + n2) + (11/48) * max(n1, n2)
        # Also check if we DON'T put d1, d2 inside N1, N2: i.e. what if we use Theorem 1
        # on the congruence d1*k1*a1' + d2*k2*b1' = n? (same N1, N2)
        print(f"a={a_exp:.3f}, b={b_exp:.3f}, u={u_exp:.4f} | target={target:.4f} | BC={err_bc:.4f} (gap={err_bc-target:+.4f}) | DFI={err_dfi:.4f} (gap={err_dfi-target:+.4f})")

print("\n=== WAIT: What if we SWAP the roles of (a1', b1') and (k1, k2)?! ===")
print("Wait: k1, k2 are NOT smooth, they have R(a, k) = sum_{r|k} log(r) c_D(k/r).")
print("What if we expand c_D(m1) = -sum_{t1<=D} mu(t1) 1_{t1|m1}, so m1' IS smooth?!")
print("Let m1 = t1*m1', m2 = t2*m2'. Then:")
print("  (d1*t1*a1'*r) * m1' + (d2*t2*b1'*s) * m2' = n")
print("  OR (d1*a1') * (t1*r*m1') + (d2*b1') * (t2*s*m2') = n")
print("Let's check BC Cor 1 when (m1, m2) = (a1'*m1', b1'*m2') (BOTH smooth divisor functions!)\nand (n2, n1) = (d1*t1*r, d2*t2*s)!")
for a_exp, rho in [(0.25, 0.15), (0.25, 0.30), (0.25, 0.45), (0.25, 0.60), (1/3, 0.30), (1/3, 0.55)]:
    delta = (127/256 - a_exp) / 2
    u_exp = 1/16
    # Q = d*t*r <= n^(u_exp + delta + rho)
    q_exp = u_exp + delta + rho
    # Here alpha_{n1} is supported on n1 = d2*t2*s (size Q2 = n^q_exp), with L2 norm sqrt(Q2)
    #Wait: summing over d1,t1,d2,t2 is INCLUDED in the single sum over n1=d2*t2*s, n2=d1*t1*r!!
    # NO extra d1*d2 loss!! Wait: n1 = d2*t2*s has arbitrary weight alpha(n1) = sum_{d2*t2*s=n1} mu(d2)mu(t2)log(s)!
    # YES!! ||alpha||_2 <= sqrt(Q) * (log n)^C!
    # Wait: M1 = a1'*m1' ~ n / Q has divisor weight d_2(u1), NOT smooth 1! (Actually it's a convolution of two smooths)
    # If we just treat m1' as smooth (fixing a1' in Q? No, M1 = a1' or M1 = m1'):
    # First check M1 = a1'*m1' if it were smooth: N1 = N2 = Q, ||a||_2 = ||b||_2 = sqrt(Q)
    # Error = Q * Q^(7/10) * Q^(1/4) = Q^(39/20) = Q^(1.95)!
    # For Q^(1.95) << n, need Q < n^(20/39) = n^0.5128!
    err_q = 1.95 * q_exp
    print(f"  [if u=a'*m' smooth] a={a_exp:.3f}, rho={rho:.2f}: Q=n^{q_exp:.4f} => Q^1.95 = n^{err_q:.4f} (need < 1.0000, {'PASS!' if err_q < 1.0 else 'FAIL'})")
