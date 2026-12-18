import math

# =============================================================================
# Round 29: Check ALL remaining escape routes on rho in [17/33, 0.6270]:
#   Route B: Factoring r = u*v (Vaughan Type I + II) + C1 = d1*t1*a1'*m1'
# =============================================================================

print("=== Route B: Factoring r = u*v (Vaughan Type II) + C1 = d1*t1*a1'*m1' ===")
for alpha in [0.25, 0.29, 1/3]:
    delta = (127/256 - alpha) / 2
    rho_max = 1.0 - alpha - delta
    max_dt = 1/16 + delta
    # Max V_prod = U_v * V_v so that Q1 = d1 * t1 * d_r < n^(1/2 - eps):
    max_vprod = 0.5 - max_dt
    u_v = max_vprod / 2
    print(f"alpha={alpha:.4f}, rho_max={rho_max:.4f}, max(d*t)={max_dt:.4f}:")
    print(f"  Type I works for d_r <= n^{max_vprod:.4f} (so U_v = V_v = n^{u_v:.4f})")
    print(f"  Remaining Type II: u_r in [n^{u_v:.4f}, n^{rho_max - u_v:.4f}]")
    print(f"  Check v_r max = n^{rho_max - u_v:.4f} (which is < 17/33 = 0.5152!), but u_r is arbitrary.")
    # Now check: if we keep x = (d1*a1') * (t1*m1') * u_r * v_r,
    # we have TWO arbitrary factors (u_r, v_r) AND a free factor a1' in [0.1875, 0.3333]!
    # Wait: what is the size of (a1' * u_r) vs (d1 * t1 * m1' * v_r)?
    # In x + y = 2p, if we do dispersion / bilinear on y, we STILL need y = b1*s*m2 to be well-distributed
    # in arithmetic progressions mod q! And q is the product of all variables we fix on the x-side.
    # To get BV on y, we need the FIXED x-side modulus < n^(1/2) (or n^(1/2 + delta) via BFI/Maynard/Pascadi)!
    # Let's check: in Type II, x = a1' * (d1*t1*m1') * u_r * v_r.
    # The ONLY smooth factor is a1' (<= n^0.3333, and at alpha=0.25, a1' >= n^0.1875)!
    # Wait: if we do NOT fix a1', then the fixed part on x-side is n / a1' >= n^(2/3) > n^(1/2)!
    # Even with BFI/Pascadi/Maynard level of distribution for primes/b22, can we reach mod q ~ n^(2/3) = n^0.6667?!
    print(f"  If only a1' is free: fixed modulus q = n/a1' in [n^{1-alpha:.4f}, n^{1-(alpha-1/16):.4f}] = [n^{1-alpha:.4f}, n^{1.0625-alpha:.4f}]!")
