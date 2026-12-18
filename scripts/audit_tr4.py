import math
import numpy as np

# Round 18: Numerical audit of Tr(K^4) vs Tr(K_abs^4) vs R*C^2 vs C^4
# for R ~ n^0.60, C ~ n^0.40 (the EXACT worst-case B22 prime-dominant regime!).

def sieve_mu(N):
    mu = [0] * (N + 1)
    is_prime = [True] * (N + 1)
    is_prime[0] = is_prime[1] = False
    mu[1] = 1
    primes = []
    for i in range(2, N + 1):
        if is_prime[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > N:
                break
            is_prime[i * p] = False
            if i % p == 0:
                mu[i * p] = 0
                break
            else:
                mu[i * p] = -mu[i]
    return mu, is_prime

def audit_tr4(p, mode="mu"):
    n = 2 * p
    mu, _ = sieve_mu(n)
    C_lo = int(0.6 * (n ** 0.40))
    C_hi = int(1.2 * (n ** 0.40))
    R_lo = int((n / 3) / C_hi)
    R_hi = int((2 * n / 3) / C_lo)
    if R_hi - R_lo > 1000:
        mid = (R_lo + R_hi) // 2
        R_lo, R_hi = mid - 500, mid + 500

    alpha = np.zeros(C_hi + 1, dtype=np.float64)
    if mode == "mu":
        for c in range(C_lo, C_hi + 1):
            alpha[c] = float(mu[c])
    elif mode == "rand":
        rng = np.random.default_rng(123)
        for c in range(C_lo, C_hi + 1):
            alpha[c] = 1.0 if rng.random() < 0.5 else -1.0

    R_len = R_hi - R_lo + 1
    C_len = C_hi - C_lo + 1
    K = np.zeros((R_len, R_len), dtype=np.float64)
    K_abs = np.zeros((R_len, R_len), dtype=np.float64)
    nz_C = [c for c in range(C_lo, C_hi + 1) if alpha[c] != 0.0]

    for ir, r in enumerate(range(R_lo, R_hi + 1)):
        for c1 in nz_C:
            x = c1 * r
            if x >= n:
                break
            y = n - x
            c2_lo = max(C_lo, (y + R_hi - 1) // R_hi)
            c2_hi = min(C_hi, y // R_lo)
            if c2_lo > c2_hi:
                continue
            a1 = alpha[c1]
            for c2 in range(c2_lo, c2_hi + 1):
                if y % c2 == 0 and alpha[c2] != 0.0:
                    s = y // c2
                    if R_lo <= s <= R_hi:
                        K[ir, s - R_lo] += a1 * alpha[c2]
                        K_abs[ir, s - R_lo] += abs(a1 * alpha[c2])

    K2 = K @ K
    K2_abs = K_abs @ K_abs
    tr4 = float(np.sum(K2 * K2))
    tr4_abs = float(np.sum(K2_abs * K2_abs))
    # Degenerate 4-cycles: sum_{r1, s1, s2} K(r1,s1)^2 K(r1,s2)^2 (r1=r2) + (s1=s2) - (r1=r2,s1=s2)
    row_sq = np.sum(K * K, axis=1)
    deg_r = float(np.sum(row_sq * row_sq))
    deg_diag = float(np.sum(K ** 4))
    deg_total = 2 * deg_r - deg_diag
    nondeg = tr4 - deg_total

    bound_tr4 = tr4 ** 0.25
    print(f"[{mode:4s}] p={p:6d} R={R_len:4d} C={C_len:3d} | R*C^2={R_len*C_len**2:10d}, C^4={C_len**4:11d}")
    print(f"       Tr(K^4)={tr4:11.1f}, Tr(K_abs^4)={tr4_abs:12.1f}, ratio={tr4/max(tr4_abs,1):.5f}")
    print(f"       deg_4cyc={deg_total:10.1f}, nondeg_4cyc={nondeg:11.1f}, Tr(K^4)/(R*C^2)={tr4/(R_len*C_len**2):.3f}")
    print(f"       Tr(K^4)^(1/4) / C = {bound_tr4 / C_len:.4f} (need -> 0!)")

for p in [10007, 25013, 60013]:
    audit_tr4(p, "mu")
    audit_tr4(p, "rand")
