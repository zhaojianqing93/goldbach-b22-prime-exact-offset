import math
import numpy as np

# =============================================================================
# Round 23: Check M_alpha(s1, s2) = (K^2)[s1, s2] distribution and
# whether |M_alpha(s1, s2)| << C^2 / R on average (and pointwise)!
# =============================================================================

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

N_max = 100000
mu, _ = sieve_mu(N_max)

for p in [5003, 15013]:
    n = 2 * p
    C_lo = int(0.7 * (n ** 0.40))
    C_hi = int(1.4 * (n ** 0.40))
    R_lo = max(2, int((n / 3) / C_hi))
    R_hi = int((2 * n / 3) / C_lo)
    R_len = R_hi - R_lo + 1
    C_len = C_hi - C_lo + 1

    K1 = np.zeros((R_len, R_len), dtype=np.float64)
    Kmu = np.zeros((R_len, R_len), dtype=np.float64)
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
            m1 = mu[c1]
            for c2 in range(c2_lo, c2_hi + 1):
                if y % c2 == 0:
                    s = y // c2
                    if R_lo <= s <= R_hi:
                        K1[ir, s - R_lo] += 1.0
                        if m1 and mu[c2]:
                            Kmu[ir, s - R_lo] += m1 * mu[c2]

    M1 = K1 @ K1
    Mmu = Kmu @ Kmu
    mask = ~np.eye(R_len, dtype=bool)
    off1 = M1[mask]
    offmu = Mmu[mask]
    odd = np.array([r % 2 == 1 for r in range(R_lo, R_hi + 1)])
    mask_odd = np.outer(odd, odd) & mask
    off1_o = M1[mask_odd]
    offmu_o = Mmu[mask_odd]

    scale = (C_len ** 2) / R_len
    print(f"p={p}, R={R_len}, C={C_len}, C^2/R={scale:.2f}:")
    print(f"  [all] mean(M1)={np.mean(off1):.3f}, rms(M1)={np.sqrt(np.mean(off1**2)):.3f} | mean(Mmu)={np.mean(offmu):+.4f}, rms(Mmu)={np.sqrt(np.mean(offmu**2)):.3f}")
    print(f"  [odd] mean(M1)={np.mean(off1_o):.3f}, rms(M1)={np.sqrt(np.mean(off1_o**2)):.3f} | mean(Mmu)={np.mean(offmu_o):+.4f}, rms(Mmu)={np.sqrt(np.mean(offmu_o**2)):.3f}")
    print(f"  rms(Mmu)/rms(M1) = {np.sqrt(np.mean(offmu**2)) / np.sqrt(np.mean(off1**2)):.4f}")
