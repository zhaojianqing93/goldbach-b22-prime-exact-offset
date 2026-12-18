import math
import numpy as np

# =============================================================================
# Round 30: Test Schur-test norm max_{s1} sum_{s2} |E^2(s1, s2)| for E = K_1 - Main_1
# AND inspect the pointwise size of M(s1, s2) = (E^2)[s1, s2] for fixed s1 != s2!
# =============================================================================

def test_schur_E2(p_list):
    for p in p_list:
        n = 2 * p
        C_lo = int(0.7 * (n ** 0.40))
        C_hi = int(1.4 * (n ** 0.40))
        C_len = C_hi - C_lo + 1
        R_lo = max(3, int((n / 3) / C_hi))
        R_hi = int((2 * n / 3) / C_lo)
        # Restrict to odd r, s coprime to 2*p
        rs = [r for r in range(R_lo, R_hi + 1) if r % 2 == 1 and r != p]
        M_dim = len(rs)
        idx = {r: i for i, r in enumerate(rs)}

        # Build K_1 on odd r, s
        K = np.zeros((M_dim, M_dim), dtype=np.float64)
        for c1 in range(C_lo, C_hi + 1):
            for r in rs:
                rem = n - c1 * r
                if rem <= 0:
                    continue
                # c2 * s = rem, c2 in [C_lo, C_hi], s in rs
                c2_min = max(C_lo, (rem + R_hi - 1) // R_hi)
                c2_max = min(C_hi, rem // R_lo)
                for c2 in range(c2_min, c2_max + 1):
                    if rem % c2 == 0:
                        s = rem // c2
                        j = idx.get(s)
                        if j is not None:
                            K[idx[r], j] += 1.0

        # Continuous main term for odd r, s: for fixed r, s with (r,s)=1,
        # c1*r + c2*s = n = 2p (even). Since r, s odd, c1 and c2 have same parity.
        # Number of integer solutions in [C_lo, C_hi]^2 is ~ len(I(r,s)) / s,
        # where I(r,s) = [max(C_lo, (n - C_hi*s)/r), min(C_hi, (n - C_lo*s)/r)].
        #Wait: exact continuous density is len(I)/s (for gcd(r,s)=1), and for gcd(r,s)=g>1,
        # if g | n (impossible for odd r,s!=p) else 0! Wait: gcd(r,s) can be odd g >= 3!
        # If g = gcd(r, s) > 1 and g does not divide 2p, then K[r, s] = 0!
        # Let's test BOTH:
        #   Main_cont(r, s) = max(0, hi - lo) / s  (ignoring gcd)
        #   Main_cop(r, s)  = (max(0, hi - lo) / s) if gcd(r, s) == 1 else 0
        Main_cont = np.zeros((M_dim, M_dim), dtype=np.float64)
        Main_cop = np.zeros((M_dim, M_dim), dtype=np.float64)
        for i, r in enumerate(rs):
            for j, s in enumerate(rs):
                lo = max(C_lo, (n - C_hi * s) / r)
                hi = min(C_hi, (n - C_lo * s) / r)
                if hi > lo:
                    val = (hi - lo) / s
                    Main_cont[i, j] = val
                    if math.gcd(r, s) == 1:
                        Main_cop[i, j] = val

        for name, Main in [("cont", Main_cont), ("cop ", Main_cop)]:
            E = K - Main
            E2 = E @ E
            op_E = np.linalg.norm(E, 2)
            # Schur bound on E^2: max row L1 norm of E^2
            row_l1 = np.sum(np.abs(E2), axis=1)
            schur_max = np.max(row_l1)
            schur_med = np.median(row_l1)
            # Off-diagonal RMS of E^2
            off_mask = ~np.eye(M_dim, dtype=bool)
            off_rms = np.sqrt(np.mean(E2[off_mask] ** 2))
            off_mean_abs = np.mean(np.abs(E2[off_mask]))
            diag_mean = np.mean(np.diag(E2))
            target_C2 = C_len ** 2
            print(
                f"p={p:5d} [{name}] R={M_dim:3d} C={C_len:2d} | "
                f"op(E)={op_E:5.2f} (op/C={op_E/C_len:.3f}) | "
                f"diag={diag_mean:5.2f} off_mean|E2|={off_mean_abs:.3f} (C^2/R={target_C2/M_dim:.2f}) | "
                f"sqrt(schur_med)/C={math.sqrt(schur_med)/C_len:.3f} sqrt(schur_max)/C={math.sqrt(schur_max)/C_len:.3f}"
            )

test_schur_E2([2003, 5003, 10007, 20011])
