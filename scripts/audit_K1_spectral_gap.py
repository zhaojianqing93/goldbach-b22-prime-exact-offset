import math
import numpy as np

# =============================================================================
# Round 22: Spectral Gap Audit of the Unweighted Integer Matrix
#   K_1(r, s) = #{(c1, c2) in [C, 2C]^2 : c1 * r + c2 * s = 2*p}
# for R ~ n^0.60, C ~ n^0.40!
# Question: Does K_1 have a MASSIVE spectral gap (lambda_1 ~ C, lambda_2 << C)?
# =============================================================================

for p in [2003, 5003, 10007, 20011]:
    n = 2 * p
    C_lo = int(0.7 * (n ** 0.40))
    C_hi = int(1.4 * (n ** 0.40))
    R_lo = max(2, int((n / 3) / C_hi))
    R_hi = int((2 * n / 3) / C_lo)
    R_len = R_hi - R_lo + 1
    C_len = C_hi - C_lo + 1

    K = np.zeros((R_len, R_len), dtype=np.float64)
    for ir, r in enumerate(range(R_lo, R_hi + 1)):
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
                    if R_lo <= s <= R_hi:
                        K[ir, s - R_lo] += 1.0

    evals = np.linalg.eigvalsh(K)
    idx = np.argsort(np.abs(evals))[::-1]
    top8 = evals[idx[:8]]
    # Also restrict K to odd r, s (since primes > 2 are all odd!)
    odd_idx = [i for i, r in enumerate(range(R_lo, R_hi + 1)) if r % 2 == 1]
    K_odd = K[np.ix_(odd_idx, odd_idx)]
    ev_odd = np.linalg.eigvalsh(K_odd)
    idx_o = np.argsort(np.abs(ev_odd))[::-1]
    top8_o = ev_odd[idx_o[:8]]
    print(f"p={p:5d} R={R_len:3d} C={C_len:2d} (sqrtC={math.sqrt(C_len):.2f}):")
    print("  all top8:", [round(float(x), 2) for x in top8])
    print("  odd top8:", [round(float(x), 2) for x in top8_o])
    print(f"  odd |lambda_2| / |lambda_1| = {abs(top8_o[1])/abs(top8_o[0]):.4f}, |lambda_2| / C = {abs(top8_o[1])/C_len:.4f}, |lambda_2| / sqrt(C) = {abs(top8_o[1])/math.sqrt(C_len):.3f}")
